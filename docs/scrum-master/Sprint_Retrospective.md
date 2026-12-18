# Retrospective on the first robot demonstration

## What worked

Checking the LED independently made it possible to isolate display problems before testing the camera link. Keeping the K210 and micro:bit in the same shot made it possible to check each ID against its digit. The two task folders shared identical camera and receiver code, so the repository stores each program once.

## What changed after testing

The unknown-face photograph showed an unregistered result next to an earlier ID 1 digest. A viewer could reasonably attribute that digest to the current face. The original program kept the key message after the subject changed.

The [revised recognition logic](https://github.com/liuqiting/ProjectRobot2_2026/blob/b8405cfc68f9d68f05bb0c14a0b48c36ab4a4203/Tasks2_3/K210/main.py#L61-L77) clears the old message when the confirmed ID changes, when a match is lost or when three seconds expire. The separate three-frame rule delays confirmation. That delay may matter in a short demonstration. A PC test verified the state transitions. No new hardware footage is available yet.

## Next checks

| Lead | Action | Evidence needed |
|---|---|---|
| Developer | Hash ID 1, then show ID 2, an unknown face and an empty frame in separate trials. Hold the same confirmed face for a timeout trial. | A recording shows the old prefix disappearing on a change or within three seconds on an unchanged match. |
| Developer | Present one face, interrupt after two frames and present it again. | A timestamped trace shows a fresh run of three matching frames before confirmation. |
| Product Owner | Separate matching scores from accuracy. Record expected and observed IDs for each trial before reporting any rate. | A trial log includes successes, errors and the total number of trials. |
| Scrum Master | Save the build ID at capture time and update the task ledger at each review. | A dated entry links each result to a revision and a specific test. |

If the shared robot is unavailable, keep these checks open and retain the original demonstration. Avoid showing full digests, participant images or private links in the public repository.

## 18 December follow-up

The final slides show the terminal commands and their outputs. I reran both desktop checks after integrating the three roles. This confirmed that repository integration preserved the tested software behaviour. Follow-up timing and display checks on the revised hardware remain outside the recorded demonstration.
