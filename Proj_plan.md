| ID | Task | Optimistic (d) | Likely (d) | Pessimistic (d) | Expected (d) | Depends On |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| T1 | Scope & system design | 1 | 2 | 3 | 2.0 | — |
| T2 | Data / environment setup | 1 | 2 | 4 | 2.2 | T1 |
| T3 | Core implementation | 3 | 5 | 8 | 5.2 | T2 |
| T4 | Verification & testing | 2 | 3 | 5 | 3.2 | T3 |
| T5 | Final report & handoff | 1 | 2 | 3 | 2.0 | T4 |

gantt
    title Engineering Project Timeline
    dateFormat YYYY-MM-DD
    section Planning & Setup
    Scope & system design     :t1, 2026-12-14, 2d
    Data / environment setup  :t2, after t1, 3d
    section Build & Verify
    Core implementation       :t3, after t2, 5d
    Verification & testing    :t4, after t3, 3d
    Final report & handoff    :t5, after t4, 2d
