# Project Robot 2 sprint plan

**17–19 December 2026**

The sprint goal is to demonstrate how a face becomes a digit on the micro:bit and show what happens to the face feature after recognition. A viewer should be able to connect every demonstration to a specific source revision.

## Scope and order

The [user stories](https://github.com/liuqiting/ProjectRobot2_2026/blob/product-owner/docs/product-owner/User_Stories.md) and [backlog](https://github.com/liuqiting/ProjectRobot2_2026/blob/product-owner/docs/product-owner/Product_Backlog.xlsx) use P01–P12 in priority order. Board access comes first because the two participants share one robot. Documentation and desktop tests can continue after handover. All twelve items are required for this plan. A larger enrollment limit and extra motor controls stay outside the sprint.

| Epic | IDs | Work and dependency | Lead role |
|---|---|---|---|
| Hardware and feedback | P01–P02 | Preserve each role branch. Check digits on the board before relying on camera input. | Developer |
| Recognition and privacy | P03–P05 | Register two volunteers, compare camera IDs with digits, check rejection and inspect the digest display. Turn observed faults into regression tests. | Developer |
| Verification and reporting | P06–P09 | Tie the footage to its build. Review the ledger, privacy controls, career plan and external links. | Product Owner and Scrum Master |
| Delivery | P10–P12 | Verify the demo URL before PDF export. Check merged source and reports before submitting. | Developer and Product Owner |

Roles describe responsibilities. The repository owner can perform all three roles. Sharing a device does not establish shared authorship.

## Checkpoints and capacity

The first checkpoint was reconstructed on 17 December after the code commits. The seven-task target was set at that review. No earlier daily measurements were available.

| Checkpoint | Planned open | Decision |
|---|---:|---|
| 17 Dec review and update | 7 | Review P01–P05 against the original footage and PC test run. Record the build decision separately. |
| 18 Dec close | 3 | Finish P06–P09. Use the available board window for a revised-build retest if possible. Check both personal links before closing P09. |
| 19 Dec close | 0 | Complete P10–P12. Allow time for video processing, link checks and final submission before 20 December. |

## Working agreement

The Product Owner accepts each story against its stated test. The Developer records the revision and observed output. The Scrum Master records an item as done only once the evidence exists. An unfinished or reopened item counts as one remaining task. Task count measures scope, not effort.

At each handover, record the installed build and restart the camera to clear session templates. Keep photographs local. Use only authorized footage in a public video. If revised firmware cannot be retested, demonstrate the original version and describe the revision as tested offline.

[Open the burndown workbook](Burndown_Chart.xlsx) and compare the ledger with the [review](Sprint_Review.md) before accepting each checkpoint.
