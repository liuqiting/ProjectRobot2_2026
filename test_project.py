"""
Project Robot 2 | Offline regression tests
Run python test_project.py on a PC from this package.
These tests exercise program logic with simulated time and synthetic data.
Camera inference, physical buttons and real UART timing require the robot.
"""

import hashlib
import importlib.util
import struct
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


led = load("led", "Task1/microbit_display.py")
uart = load("receiver", "Tasks2_3/microbit/microbit_k210.py")
camera = load("camera", "Tasks2_3/K210/main.py")
pc = load("pc", "Tasks2_3/PC/face_hash.py")
# Replace firmware-only APIs for offline tests.
camera.time = SimpleNamespace(ticks_diff=lambda a, b: a - b)


class RobotTests(unittest.TestCase):
    def test_buttons(self):
        for index in range(3):
            self.assertEqual(led.next_index(index, 1), (index + 1) % 3)
            self.assertEqual(led.next_index(index, 2), (index - 1) % 3)
            self.assertEqual(led.next_index(index, 3), 0)

    def test_protocol(self):
        receiver = uart.Receiver()
        for slot, expected in [(0, "1"), (1, "2"), (None, "?")]:
            data = camera.packet(True, slot).encode()
            self.assertEqual(receiver.update(data, 0), expected)
        self.assertIsNone(receiver.update(b"#", 2000))

    def test_corrupt_packets(self):
        for bad in [b"$08Y0X,#", b"$08Y00,x#", b"$08Y02,#", b"$08Y00#", b"$08N#"]:
            self.assertIsNone(uart.Receiver().update(bad, 0))

    def test_chunks_and_resync(self):
        receiver = uart.Receiver()
        self.assertIsNone(receiver.update(b"noise$08Y", 0))
        self.assertIsNone(receiver.update(b"00,#", 501))
        receiver.update(b"$abc$08", 502)
        self.assertEqual(receiver.update(b"Y01,#", 510), "2")
        self.assertEqual(receiver.update(b"$08N,#$08Y00,#", 520), "1")

    def test_stability(self):
        s = camera.Recognition()
        seq = [0, 0, 1, 1, 1, None, 1]
        self.assertEqual([s.observe(v, i) for i, v in enumerate(seq)],
                         [None, None, None, None, 1, None, None])

    @patch("builtins.print")
    def test_enrollment(self, console):
        s = camera.Recognition()
        s.key_action([1], 0)
        s.observe(0, 1)
        s.key_action([1], 1)
        self.assertEqual(len(s.templates), 1)
        s.observe(None, 2)
        s.key_action([2], 2)
        s.key_action([3], 3)
        self.assertEqual(s.templates, [[1], [2]])

    @patch("builtins.print")
    def test_digest_clearing(self, console):
        for slot, when in [(1, 4), (None, 4), (0, 3002)]:
            s = camera.Recognition()
            s.templates = [[1], [2]]
            for tick in range(3):
                s.observe(0, tick)
            with patch.object(camera, "digest_face_feature", return_value="a" * 64):
                s.key_action([1], 2)
            self.assertIn("SHA-256", s.message)
            s.observe(slot, when)
            self.assertEqual(s.message, "")

    def test_float_encoding(self):
        # Cross a block boundary to check the streaming implementation.
        modules = {"uhashlib": hashlib, "ustruct": struct, "ubinascii": __import__("binascii")}
        values = [i / 8.0 for i in range(33)]
        with patch.dict(sys.modules, modules):
            result = camera.digest_face_feature(values)
        self.assertTrue(pc.verify_digest(pc.feature_bytes(values), result))
        self.assertFalse(pc.verify_digest(b"changed", result))


if __name__ == "__main__":
    unittest.main(verbosity=2)
