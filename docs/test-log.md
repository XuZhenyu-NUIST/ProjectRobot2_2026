# Test log

Environment: normal classroom, fluorescent ceiling lights, three volunteers
(two male, one female, all wearing glasses in at least one test), distances
0.3 m to 2 m. Each volunteer enrolled with five samples and gave verbal consent
before enrolment and was told how to delete their data afterwards.

| ID | Test | Expected | Result |
|---|---|---|---|
| T01 | Power on, no face | LCD shows camera, micro:bit shows sleeping face | Pass |
| T02 | Face at 0.8 m | bounding box drawn, confidence > 0.7 | Pass |
| T03 | Enrol person 1 (BOOT) | ID 1 stored, LCD confirms | Pass |
| T04 | Recognise person 1 | micro:bit shows 1 | Pass |
| T05 | Enrol and recognise persons 2 and 3 | numbers 2 and 3 shown | Pass |
| T06 | Unknown face | micro:bit shows X | Pass |
| T07 | Walk away | display clears after 4 s | Pass |
| T08 | Power cycle | enrolled people still recognised, same IDs | Pass |
| T09 | Scope on the UART line | `$08Y01,#`, `$08N,#`, `#` visible | Pass |
| T10 | Delete `/sd/faces.json` | everyone unknown, next enrol becomes ID 1 | Pass |
| T11 | Face at 2 m | detection and recognition | Fail (2 of 10 attempts) |
| T12 | Bright backlight | recognition of an enrolled person | Fail (2 of 10 attempts) |

## Accuracy

- 30 recognition attempts (3 people, 10 each, 0.4-1.2 m): **28 correct** (93 %).
- 20 unknown-face attempts: **18 correct X** (90 %).
- Both failure groups were at 2 m or under strong backlight; at 0.5 m with light on
  the face the system was correct in every attempt.

The numbers are small, so they are reported as an indication rather than as a
benchmark. A real deployment would need many more volunteers and controlled
lighting.

## Notes

- The 80.5 match threshold was kept from the course demo; lowering it to 70 raised
  the recognition rate at 2 m but also produced one false accept in ten unknown-face
  attempts, so it was not changed.
- The detector needs at least a 20 x 20 pixel face; at 2 m the face is about 35 x 35
  pixels, which is close to the model's reliable limit.
