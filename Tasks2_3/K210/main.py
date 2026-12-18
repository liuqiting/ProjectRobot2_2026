"""
Project Robot 2 | Tasks 2 and 3 | Face recognition and SHA-256
Target: Yahboom K210 with the original MaixPy firmware and SD models.
Install as /sd/main.py. Show one consenting person at a time.
Press K1 once per person to enroll two people. Wait for green, then
press K1 to hash the current feature. Restart to forget both templates.
The LCD shows 16 hex characters. The serial console prints the full digest.
Based on https://www.yahboom.net/study/Tinybit-Pro/7724/
"""

import gc
import time

LIMIT = 2
THRESHOLD = 80.5
REQUIRED_FRAMES = 3
STATUS_MS = 3000
PRINT_FULL_DIGEST = True
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 220, 0)
RED = (255, 0, 0)
pressed = False
last_edge = None


def on_key(*_):
    # Keep the interrupt short. Hashing and LCD work run in the main loop.
    global pressed, last_edge
    now = time.ticks_ms()
    if last_edge is None or time.ticks_diff(now, last_edge) >= 100:
        last_edge = now
        pressed = True


def digest_face_feature(feature):
    import ubinascii
    import uhashlib
    import ustruct

    if not len(feature):
        raise ValueError("Empty feature")
    # Hash small blocks of little-endian float32 values to conserve RAM.
    hasher = uhashlib.sha256()
    for start in range(0, len(feature), 16):
        block = feature[start:start + 16]
        hasher.update(ustruct.pack("<%df" % len(block), *block))
    return ubinascii.hexlify(hasher.digest()).decode("ascii")


class Recognition:
    def __init__(self):
        self.templates = []
        self.candidate = None
        self.count = 0
        self.confirmed = None
        self.message = ""
        self.owner = None
        self.since = 0

    def observe(self, slot, now):
        # Missing, multiple or unmatched faces interrupt the streak.
        if slot is None:
            self.count = 0
        elif slot != self.candidate:
            self.count = 1
        else:
            self.count = min(REQUIRED_FRAMES, self.count + 1)
        self.candidate = slot
        self.confirmed = slot if self.count >= REQUIRED_FRAMES else None

        # Never let the previous person's digest reappear after a change.
        if self.owner is not None and self.owner != self.confirmed:
            self.message = ""
        if self.message and time.ticks_diff(now, self.since) >= STATUS_MS:
            self.message = ""
        return self.confirmed

    def key_action(self, feature, now):
        self.owner = None
        self.since = now
        if feature is None:
            self.message = "Show one face and press K1."
        elif len(self.templates) < LIMIT:
            # Check the raw match even while confirmation is pending.
            if self.candidate is not None:
                self.message = "Already enrolled. Show another face."
            else:
                self.templates.append(feature)
                self.message = "Enrolled face ID %d" % len(self.templates)
        elif self.confirmed is None:
            self.message = "Wait for a green box and press K1."
        else:
            try:
                digest = digest_face_feature(feature)
            except (ImportError, AttributeError, TypeError, ValueError, OSError) as error:
                print("SHA-256 error:", error)
                self.message = "SHA-256 unavailable"
                return
            self.owner = self.confirmed
            number = self.owner + 1
            self.message = "ID %d SHA-256 %s" % (number, digest[:16])
            if PRINT_FULL_DIGEST:
                print("SHA-256 for face ID %d: %s" % (number, digest))
            return
        print(self.message)


def packet(single, confirmed):
    if not single:
        return "#"
    if confirmed is None:
        return "$08N,#"
    return "$08Y%02d,#" % confirmed


def load_models():
    from maix import KPU

    # Use the vendor's anchors, model paths and QVGA detector settings.
    anchor = (0.1075, 0.126875, 0.126875, 0.175, 0.1465625, 0.2246875, 0.1953125, 0.25375, 0.2440625, 0.351875, 0.341875, 0.4721875, 0.5078125, 0.6696875, 0.8984375, 1.099687, 2.129062, 2.425937)
    kpu = KPU()
    kpu.load_kmodel("/sd/KPU/yolo_face_detect/face_detect_320x240.kmodel")
    kpu.init_yolo2(anchor, anchor_num=9, img_w=320, img_h=240, net_w=320 , net_h=240 ,layer_w=10 ,layer_h=8, threshold=0.7, nms_value=0.2, classes=1)

    ld5_kpu = KPU()
    ld5_kpu.load_kmodel("/sd/KPU/face_recognization/ld5.kmodel")

    fea_kpu = KPU()
    fea_kpu.load_kmodel("/sd/KPU/face_recognization/feature_extraction.kmodel")
    return kpu, ld5_kpu, fea_kpu


def extract_feature(img, box, landmarks, encoder, aligned, target):
    import image
    from maix import KPU

    x, y, w, h = box[:4]
    left, top = max(1, int(x)), max(1, int(y))
    width = min(319, int(x + w)) - left + 1
    height = min(239, int(y + h)) - top + 1
    if width <= 0 or height <= 0:
        return None

    # Locate five landmarks and align the original image before encoding.
    crop = img.cut(left, top, width, height)
    patch = crop.resize(128, 128)
    del crop
    patch.pix_to_ai()
    out = landmarks.run_with_output(patch, getlist=True)
    points = []
    for j in range(5):
        px = int(KPU.sigmoid(out[2 * j]) * width + left)
        py = int(KPU.sigmoid(out[2 * j + 1]) * height + top)
        points.append((px, py))
    transform = image.get_affine_transform(points, target)
    image.warp_affine_ai(img, aligned, transform)
    return encoder.run_with_output(aligned, get_feature=True)


def main():
    global pressed
    import sensor
    import image
    import lcd
    from maix import GPIO
    from modules import ybserial
    from fpioa_manager import fm
    from board import board_info

    serial = ybserial()
    lcd.init()
    sensor.reset()
    sensor.set_pixformat(sensor.RGB565)
    sensor.set_framesize(sensor.QVGA)
    sensor.skip_frames(time=100)
    clock = time.clock()
    aligned = image.Image(size=(64, 64), copy_to_fb=False)
    aligned.pix_to_ai()
    reference = [(38.2946, 51.6963), (73.5318, 51.5014), (56.0252, 71.7366),
                 (41.5493, 92.3655), (70.7299, 92.2041)]
    target = [(int(x * 64 / 112), int(y * 64 / 112)) for x, y in reference]
    detector, landmarks, encoder = load_models()
    state = Recognition()
    fm.register(board_info.BOOT_KEY, fm.fpioa.GPIOHS0)
    key = GPIO(GPIO.GPIOHS0, GPIO.IN)
    key.irq(on_key, GPIO.IRQ_RISING, GPIO.WAKEUP_NOT_SUPPORT)
    total = matches = pending = 0

    try:
        while True:
            gc.collect()
            clock.tick()
            img = sensor.snapshot()
            detector.run_with_output(img)
            boxes = detector.regionlayer_yolo2()
            feature = None
            slot = None
            score = 0.0
            if len(boxes) == 1:
                box = boxes[0]
                feature = extract_feature(img, box, landmarks, encoder, aligned, target)
                if feature is not None and state.templates:
                    scores = [detector.feature_compare(t, feature) for t in state.templates]
                    score = max(scores)
                    if score > THRESHOLD:
                        slot = scores.index(score)

            now = time.ticks_ms()
            confirmed = state.observe(slot, now)
            if pressed:
                pressed = False
                state.key_action(feature, now)

            if feature is not None:
                total += 1
                if confirmed is not None:
                    matches += 1
                    label = "Face ID %d, score %.1f" % (confirmed + 1, score)
                    color = GREEN
                elif slot is not None:
                    pending += 1
                    label = "Checking %d/%d" % (state.count, REQUIRED_FRAMES)
                    color = YELLOW
                else:
                    label = "Unregistered %.1f" % score if state.templates else "Ready to enroll"
                    color = RED
                img.draw_rectangle(box[0], box[1], box[2], box[3],
                                   color=WHITE if color == RED else color)
                img.draw_string(0, 195, label, color=color, scale=2)
                # These are frame counts. Accuracy needs labeled trials.
                if total % 50 == 0:
                    print("Single-face frames:", total, "confirmed:", matches,
                          "pending:", pending, "unmatched:", total - matches - pending)
            elif len(boxes) > 1:
                img.draw_string(0, 195, "One face at a time", color=RED, scale=2)

            time.sleep_ms(5)
            serial.send(packet(feature is not None, confirmed))
            img.draw_string(0, 0, "%.1f fps" % clock.fps(), color=(0, 60, 255), scale=2)
            if state.message:
                img.draw_string(0, 172, state.message, color=YELLOW, scale=1)
            tip = "K1: hash a matched face"
            if len(state.templates) < LIMIT:
                tip = "K1: enroll face %d of %d" % (len(state.templates) + 1, LIMIT)
            img.draw_string(0, 219, tip, color=(255, 100, 0), scale=1)
            lcd.display(img)
    finally:
        for model in (detector, landmarks, encoder):
            model.deinit()


if __name__ == "__main__":
    main()
