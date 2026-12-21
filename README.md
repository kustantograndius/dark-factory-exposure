# Dark Factory — Exposure

Team: Cindy Livia (@cindy-livia), solo. Track: Dark Factory Hackathon
(Starfield Labs × BAND), December 2026.

This repository holds a three-seat agent factory built in BAND Desktop
and the Exposure service the factory built from the stage specifications.

## How to read this repository

- `FACTORY.md` — the factory: seats, design choices, measured costs, and
  how it catches and recovers from bad work (including the failures of
  earlier runs, disclosed plainly).
- `mandates/` — one generic mandate per seat (coordinator, implementer,
  reviewer). Each names the harness and model the seat actually ran.
- `room.json` — the full graded BAND room session export.
- `stage-1/` … `stage-4/` — the Exposure service per stage. Each folder
  is a complete service: build it with its `Dockerfile` and start it with
  the command in its `RUN.md`. The service is Python 3.12 standard
  library only, binds `0.0.0.0:$PORT`, keeps durable state in `DATA_DIR`,
  and makes no outbound calls at runtime.

Stage status and known gaps are stated in `FACTORY.md` § "Stage status".
