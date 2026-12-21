# FACTORY.md

## What this factory is

A three-seat agent factory (coordinator / implementer / checker) running
Band Desktop rooms. Each seat is an OpenCode agent served through a local
model shim. The factory builds each stage service from the stage
specification alone: the coordinator splits the spec into work items of
three sections, the implementer builds and commits each item with probe
evidence, and the checker independently builds the stage image and probes
the running container before any item is accepted.

## Configuration (final graded run)

- Room: `9d396a0d-ec6e-4a83-b1c5-fa577e6609a7` (run 26)
- Result repository: this repository
- Seats: coordinator26 / implementer26 / reviewer26, mandates in
  `mandates/` (generic; no task vocabulary)
- Dispatch: one job message per stage, mentioning the coordinator only;
  no steering messages between dispatches. Identical re-dispatches were
  sent only when a seat turn died from infrastructure (VM replacement,
  quota exhaustion, shim restart) — each is visible in `room.json`.
- Verification recipe: `bin/run-image.sh` builds the stage Dockerfile,
  exports the rootfs, and runs it isolated (host network, PORT set,
  DATA_DIR=/data). Judges run real Docker; the service is stdlib-only
  with no outbound calls.

## Model serving and quota (disclosed)

Seats request `gemini-3-flash-preview` via the shim; the shim attempts
several Gemini buckets in order and a Groq fallback, because free-tier
daily quotas are small (measured 20 Dec: gemini-3.5-flash 20 requests/day,
gemini-3.1-flash-lite 500/day; flash-preview and 3.1-preview also
exhausted by midday 20 Dec). The shim:

- compresses Band's seat guidance text (the mandate and job texts are
  passed untouched);
- trims oversized histories and collapses repeated identical job copies
  in session-restore messages;
- caps coordinator tool results hard (room-history dumps repeatedly
  re-poisoned the coordinator's context on 21 Dec);
- honours provider retry delays when marking a quota bucket exhausted;
- repairs malformed tool-call names from fallback models.

Quota exhaustion is why several seat turns were served by lite models,
whose verification tables sometimes substituted static analysis for
container probes. The coordinator returned summary-only verdicts, and
the run record in `room.json` shows both the weak tables and the
corrections. Final stage acceptance in this submission rests on the
container probes recorded there. On 21 Dec the coordinator's attempt
order was switched to Groq-first while Gemini buckets were exhausted,
and seat conversations were restarted several times when turns died in
generation; all of this is visible in `room.json`.

## Restarts and run history (disclosed)

Runs 7–25 were abandoned before this graded run, for: seat turns dying
on quota exhaustion, coordinator loops on empty-argument tool calls,
checker verdicts accepted on the builder's own unit tests, a phantom
commit hash cited by a coordinator, and VM replacements killing the
stack roughly every two hours. Run 25 in particular closed with a false
checker PASS on Work Item 1 (a FastAPI skeleton with pip installs,
against the stdlib-only environment fact). Run 26 restarted with
hardened mandates: shared-repository discipline (a commit hash is real
only inside verbatim `git log` output in the same message), coordinator
acceptance discipline (summary-only verdicts are void; table rows are
counted against requirements), implementer claim discipline (evidence
means probes against the running deliverable), and checker verdict
discipline (the first action is the verification-recipe build; a failed
build is a rejection with output).

Within run 26, the Dockerfile initially contained a `RUN mkdir` step.
This VM's builder cannot execute RUN steps (they hang), so builds timed
out; the verification tool now states that environment fact in its
failure output, and COPY-only Dockerfiles build and run successfully
here.

## Stage status

[TO FILL AT PACKAGING: per-stage finality, commit hashes, probe
evidence summary, known gaps stated plainly.]

## What is in this submission

- `stage-1/` … stage folders as built by the factory
- `room.json` — the graded room export, unedited except credential
  redaction if any appears
- `mandates/` — the three seat mandates used in the graded run
- `usage.json` — measured model usage (non-Claude/Codex seats, $0)
- Video (≤5 min) with room recording and application demo
- PDF summary
