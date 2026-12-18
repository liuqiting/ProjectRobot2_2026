# Sprint review on 17 December 2026

## Build decision

Use [6228f76](https://github.com/liuqiting/ProjectRobot2_2026/tree/6228f76ab57d1eb991b4e1d3a29505f5f1bd65b5) to explain the recorded hardware demonstration. Use [b8405cf](https://github.com/liuqiting/ProjectRobot2_2026/commit/b8405cfc68f9d68f05bb0c14a0b48c36ab4a4203) for the revised source and PC tests. The recordings predate the revision. Testing on the physical K210 and micro:bit remains open for that revision.

## What the evidence supports

| ID | Observation | Decision |
|---|---|---|
| P01 | The branch view shows main, developer, product-owner and scrum-master. | Keep all four branches for final review. |
| P02 | Three photographs show digits 1, 2 and 3. The switching clip shows button input. | Accept the original A-button demonstration. Reverse and reset controls belong to the revision. |
| P03 | Two videos show the corresponding displays. The registered examples scored 88.0 and 87.0. A photograph presented to the camera scored 63.8 and received an unknown result. | Both registered scores exceeded 80.5. The photograph fell below it. This small sample cannot establish recognition accuracy or liveness detection. |
| P04 | The K210 display showed a SHA-256 prefix for each of two IDs. The original code hashes the current feature as little-endian float32 values. | Accept prefix display. The photographs do not verify the complete serial output. |
| P05 | Eight offline regression tests and four digest checks passed. | Accept the desktop checks. Real UART timing and camera inference still need hardware tests. |
| P06 | The two builds have distinct evidence and claims. | Keep the recorded build and revision clearly labeled. |
| P07 | The story IDs match the ledger. A test entry that disagreed with the ledger triggered a count warning. | Accept the tracking materials for this checkpoint. |

## Reproduce the desktop checks

Run from the root of the revised source tree with Python 3.9 or later.

```text
python -B test_project.py
python -B Tasks2_3/PC/face_hash.py
```

The first command covers button logic, valid packets, corrupt packets, chunk handling, match stability, enrollment, digest clearing and float encoding. The second checks a known SHA-256 vector, repeated input, one changed byte and digest length. It uses synthetic bytes. It cannot authenticate a live camera result.

## Progress and remaining work

The first review closed P01–P05, leaving seven items. Documenting the build decision and checking the Agile records closed P06 and P07, leaving five. Both observations belong to 17 December. The two-item difference from the day’s target reflects documentation work completed early. The remaining work at that checkpoint included two reports, the presentation, integration and final submission.

See the [retrospective](Sprint_Retrospective.md) for the change prompted by the unknown-face test.

## 18 December integration review

The Social-Technical Analysis Report and the Career Development Plan are complete (P08 and P09). The latter includes the online CV and portfolio. All three roles were integrated without conflicts (P11). The merged code passed eight regression tests and four synthetic SHA-256 checks.

The 18 December burndown has two remaining items against three planned. The presentation is recorded and the slide deck includes the desktop output. P10 remains in progress until the Bilibili link is available. P12 remains open until the submission is confirmed. The 19 December actual is unrecorded.

## 18 December publication update

The [Bilibili demonstration](https://www.bilibili.com/video/BV1YvUazJEsF/) was published and its public page resolved. P10 is complete. The 18 December closing count is one remaining story against three planned. P12 awaits submission confirmation.
