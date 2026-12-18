# Project Robot 2 — Face recognition

This revision targets the original Yahboom Tiny:bit Pro setup. Back up both boards' programs before deploying. The two micro:bit programs replace one another. Keep the original firmware and licensed models on the K210 card.

## Task 1
Flash Task1/microbit_display.py to the micro:bit. A cycles 1, 2, 3, 1. B reverses the order. Press both together within 120 ms to reset to 1. Release before the next action.

## Tasks 2 and 3
1. Copy Tasks2_3/K210/main.py to the TF card root as main.py. Preserve the KPU directory, including yolo_face_detect/face_detect_320x240.kmodel, face_recognization/ld5.kmodel and face_recognization/feature_extraction.kmodel. The Yahboom firmware must provide ybserial and the original MaixPy modules.
2. Flash Tasks2_3/microbit/microbit_k210.py to the micro:bit. Use the original interface with P1 TX, P2 RX at 115200 baud.
3. Show one consenting participant at a time. Press K1 to enroll each of two different people. Restarting the K210 clears enrollment.
4. Check that the same slot scores above 80.5 for three consecutive frames before green confirmation. The LED shows 1 or 2. A question mark indicates an unknown or pending result. No single face for two seconds clears the LED.
5. Once both people are enrolled, press K1 on a green match. The LCD shows a 16-character digest prefix for up to three seconds. Switch faces or leave the frame to check that it clears immediately. Set PRINT_FULL_DIGEST to False before sharing the serial console publicly.
6. The digest describes a single feature sample. Different captures of the same person can produce different digests. Do not use digest equality for recognition. Keep biometric data and logs private.

## PC verification
Run these commands from the extracted folder with Python 3.9 or later.

    python Tasks2_3/PC/face_hash.py
    python Tasks2_3/PC/face_hash.py --log
    python test_project.py

The optional log contains synthetic check outcomes only. These offline tests do not validate the physical boards. Repeat the steps above before presenting the revised version as hardware-tested.

Camera pipeline adapted from the [Yahboom Tiny:bit Pro example](https://www.yahboom.net/study/Tinybit-Pro/7724/) and the supplied project code.
