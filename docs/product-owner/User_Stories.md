# Project Robot 2 user stories

The backlog puts the physical demonstration first, followed by regression checks and release work. Each ID counts once, regardless of how many tests it needs.

## P01 Role branches

As a developer, I want separate role branches so I can review each contribution.

**Acceptance test.** Keep main and three role branches accessible.

**Verification.** Branch list and Git history.

## P02 LED digits

As a demonstrator, I want a simple LED test so I can check the board before connecting the camera.

**Acceptance test.** Press A to cycle through 1, 2 and 3 on the LED matrix.

**Verification.** Three photos and a switching clip.

## P03 Face to digit

As a participant, I want to see my assigned number so I can tell whether the robot matched me.

**Acceptance test.** Two enrolled faces produce 1 and 2. An unknown face produces a question mark.

**Verification.** Two clips and an unknown-face photo.

## P04 Feature digest

As a demonstrator, I want to see a digest so I can demonstrate hashing without showing feature values.

**Acceptance test.** Press K1 on a match after two enrollments. Show a digest prefix for each ID.

**Verification.** LCD photos for IDs 1 and 2.

## P05 Regression tests

As a participant, I want old results cleared when the subject changes so I can interpret the current result.

**Acceptance test.** Check the three-frame rule, malformed packets and removal of stale digests offline.

**Verification.** 8 tests and 4 SHA-256 checks.

## P06 Build selection

As a reviewer, I want each claim linked to a build so I can reproduce the demonstration.

**Acceptance test.** Identify the hardware baseline and state which changes have only passed PC tests.

**Verification.** Sprint review, build decision.

## P07 Sprint records

As a scrum master, I want dated progress records so I can see what remains before submission.

**Acceptance test.** Match all 12 IDs across stories, plan, review and burndown. Test the formulas.

**Verification.** Two workbooks and review notes.

## P08 Social impact

As a participant, I want to know how the robot handles my data so I can decide whether to take part.

**Acceptance test.** Cover consent, retention, IP, risks and design controls under all template headings.

**Verification.** Check the completed report.

## P09 Career plan

As a student, I want to connect my robot work to a job goal so I can identify skills to improve.

**Acceptance test.** Complete all CDP sections and open both the CV and portfolio links while signed out.

**Verification.** Check both external links.

## P10 Demo and slides

As a viewer, I want to see the whole system run so I can compare the camera, LEDs and Python output.

**Acceptance test.** Show setup, digits, two IDs and Python output in a five-minute English video. Verify the link.

**Verification.** Check slides and Bilibili URL.

## P11 Integration

As a maintainer, I want one reviewed main branch so I can inspect all deliverables together.

**Acceptance test.** Merge reviewed branches into main and retain each role branch. Rerun tests on main.

**Verification.** Check graph and test output.

## P12 Final submission

As a assessor, I want a complete submission so I can trace each result to the code and evidence.

**Acceptance test.** Verify the PDF, cover, contents, links, code, Git commands, reports and slides. Save receipt.

**Verification.** Check submitted files and receipt.
