# Integration and desktop verification

18 December 2026

The role branches were merged into main using separate merge commits. The commits below are listed newest first.

```text
f750227 Merge scrum-master deliverables into main
361ea50 Merge product-owner deliverables into main
5c51ace Merge developer deliverables into main
94b1c88 Initial commit
```

The following tests were run from the merged checkout on a computer.

```text
python -B test_project.py
test_buttons (__main__.RobotTests.test_buttons) ... ok
test_chunks_and_resync (__main__.RobotTests.test_chunks_and_resync) ... ok
test_corrupt_packets (__main__.RobotTests.test_corrupt_packets) ... ok
test_digest_clearing (__main__.RobotTests.test_digest_clearing) ... ok
test_enrollment (__main__.RobotTests.test_enrollment) ... ok
test_float_encoding (__main__.RobotTests.test_float_encoding) ... ok
test_protocol (__main__.RobotTests.test_protocol) ... ok
test_stability (__main__.RobotTests.test_stability) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.001s

OK

python -B Tasks2_3/PC/face_hash.py
SHA-256 verification | Synthetic input
Original: 7e47c597bf08054f330c7d7b737a7d4ce0cf6ac53f94858889dd02879e613417
Modified: b544f0934bfbcdf219fdefe9f6571a579fe2ffcc8101ad98c6be555cb10bcf05
PASS - Known SHA-256 vector
PASS - Identical bytes
PASS - Changed byte detected
PASS - 64 hex characters
Passed 4 of 4 checks
```
