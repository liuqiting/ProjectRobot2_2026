"""
Project Robot 2 | Tasks 2 and 3 | K210 recognition receiver
Target: BBC micro:bit running MicroPython. Flash this file by itself.
Connect the K210 via the Tiny:bit Pro interface, P1 TX and P2 RX.
Show 1 or 2 for a confirmed match and ? for an unknown face.
Clear the display after two seconds without a valid result.
"""

DISPLAY_TIMEOUT_MS = 2000
PACKET_TIMEOUT_MS = 500
SYMBOLS = {b"08Y00,": "1", b"08Y01,": "2", b"08N,": "?"}


class Receiver:
    def __init__(self):
        self.packet = None
        self.started = 0
        self.received = 0
        self.symbol = None

    def update(self, message, now):
        # A partial packet cannot be completed by stale data.
        if now < self.started or now - self.started >= PACKET_TIMEOUT_MS:
            self.packet = None
        for value in message:
            if value == ord("$"):
                self.packet = bytearray()
                self.started = now
            elif self.packet is not None:
                if value == ord("#"):
                    symbol = SYMBOLS.get(bytes(self.packet))
                    self.packet = None
                    if symbol is not None:
                        self.received = now
                        self.symbol = symbol
                elif len(self.packet) < 6:
                    self.packet.append(value)
                else:
                    # Reject the entire oversized packet, including its prefix.
                    self.packet = None
        if now < self.received or now - self.received >= DISPLAY_TIMEOUT_MS:
            self.symbol = None
        return self.symbol


def main():
    from microbit import display, pin1, pin2, running_time, sleep, uart

    uart.init(baudrate=115200, tx=pin1, rx=pin2)
    receiver = Receiver()
    shown = None
    display.clear()
    while True:
        symbol = receiver.update(uart.read() or b"", running_time())
        if symbol != shown:
            if symbol is None:
                display.clear()
            else:
                display.show(symbol)
            shown = symbol
        sleep(10)


if __name__ == "__main__":
    main()
