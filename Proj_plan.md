| ID | Phase | Task | Est. Days | Depends On | Deliverable / Milestone |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **T1** | Discovery | Investigate sensors, timings & PLC I/O board | 0.5 d | — | Verified I/O map & timing spec |
| **T2** | Discovery | Read & understand existing codebase / templates | 2.0–3.0 d | — | Annotated notes on existing routines |
| **T3** | Design | Draft pseudo-code & state/sequence logic for cookie plant | 1.0 d | T1 | Complete state machine / flow logic |
| **T4** | Build | Write PLC code (main sequence, timers, interlocks, alarms) | 3.0–4.0 d | T2, T3 | Compilable PLC program in repo |
| **T5** | Verify | Debug, simulate & test edge cases / fault recovery | 1.5–2.0 d | T4 | Verified logic & test log |
| **T6** | Docs | Write technical report (architecture, I/O, test results) | 1.0–1.5 d | T5 | Final report document |
| **T7** | Docs | Create PowerPoint presentation for walkthrough | 0.5–0.75 d | T6 | Slide deck ready for review |
| **T8** | Handoff | Final review & handoff to supervisor | 0.25 d | T7 | Sign-off & repo tagged |
| **Total** | | **Estimated Project Duration** | **~9.5–13 d** | | *~8–10.5 days critical path (with T1 & T2 in parallel)* |

