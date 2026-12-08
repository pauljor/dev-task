# Open requests CSV export: Requirements

Status: Implemented 2026-12-09.
Developer: TBD (the candidate)
Source: `Junior_Software_Developer_Test_Task.pdf` (Junior Software Developer, AI-Assisted Development, 60 minute limit). No ticket, no codebase: the folder held only the PDF when this was planned (2026-12-09).

Files: [design.md](design.md) · [tasks.md](tasks.md) · [estimate.md](estimate.md) · [how it works](open-requests-csv-export-how-it-works.html) · [README.md](README.md)

## 1. Purpose

Operations needs a daily list of open service requests. Build a small script that reads a paginated mock API and exports the open requests to `open_requests.csv`.

Current state: nothing exists. The project folder contains only the task PDF (no code, no `CLAUDE.md`, no git repository, no earlier specs). Everything below is new work.

The source has no numbered acceptance criteria, so its bullets are numbered S1 to S10 in reading order for the trace.

## 2. Source trace

| Src | Source line (short) | Delivered by | State |
|---|---|---|---|
| S1 | Start at `/requests`, follow `next` until null | FR1; task 1.1; AC1 | Delivered |
| S2 | Keep only status exactly `open` | FR3; task 1.2; AC1, AC4 | Delivered |
| S3 | Dedupe open records by `id`, keep first open occurrence, keep first-seen order | FR4; task 1.2; AC1, AC4 | Delivered |
| S4 | Write `open_requests.csv` with columns `id,title` | FR5; task 1.3; AC1 | Delivered |
| S5 | Non-200 page: report path and status, nonzero exit, existing CSV untouched | FR6, FR7; task 1.4; AC2, AC3 | Delivered |
| S6 | Mock `GET /requests`: a local function returning status and JSON per path | FR2; task 1.1 | Delivered |
| S7 | Two repeatable checks: expected CSV, and page 2 returning HTTP 503 | FR8; tasks 2.1, 2.2; AC1, AC2, AC3 | Delivered |
| S8 | Short README with the exact commands to run the script and the checks | FR9; task 3.1; AC5 | Delivered |
| S9 | 3 to 5 sentences: tool name, one prompt, one suggestion changed/rejected/verified and how | FR10; task 5.1 | Gated (needs the real session) |
| S10 | Screen recording, elapsed time, recording link in the submission message, Git repo or ZIP | none | Excluded: NG1, NG2 |

Sub-tasks: the source has none.

## 3. Non-Goals

- **NG1** Screen recording and its upload (S10). A human activity, not code, not testable.
- **NG2** The submission message (recording link, elapsed minutes and seconds) and packaging as a repo or ZIP (S10). Done by the candidate after the session.
- **NG3** Real HTTP calls. S6 says a local function is sufficient.

## 4. User Stories

- **US1** As an operations team member, I want one command to produce a CSV of open requests so I can use it in the daily list. (S1 to S4)
- **US2** As an operations team member, I want a clear error and a non-zero exit when a page fails, without my last good CSV being overwritten. (S5)
- **US3** As a hiring reviewer, I want repeatable checks and exact commands so I can verify the work quickly. (S7, S8)

## 5. Functional Requirements

- **FR1** (S1) WHEN the script runs, THE SYSTEM SHALL request `/requests` first and then each path given in `next`, stopping after a response whose `next` is null.
- **FR2** (S6) THE SYSTEM SHALL provide a local function `mock_get(path)` returning a `(status, json)` pair: `(200, page 1)` for `/requests`, `(200, page 2)` for `/requests?page=2` with the exact bodies in the source, and `(404, {})` for any other path (needed only so the function is defined for every path).
- **FR3** (S2) WHEN reading items, THE SYSTEM SHALL keep only those whose `status` equals the string `open` exactly (case-sensitive, no trimming).
- **FR4** (S3) WHEN an open item has an `id` already kept, THE SYSTEM SHALL ignore it (the first open occurrence wins, including its title); kept records SHALL stay in the order first seen. A non-open item with the same id does not count as an occurrence.
- **FR5** (S4) WHEN all pages were fetched with status 200, THE SYSTEM SHALL write `open_requests.csv` with header `id,title` and one row per kept record, using the `csv` module so a title containing a comma is quoted, and exit with code 0.
- **FR6** (S5) WHEN any page returns a status other than 200, THE SYSTEM SHALL stop fetching, print the failing path and status to stderr (`ERROR: GET <path> returned HTTP <status>`) and exit with code 1.
- **FR7** (S5) WHEN a page fails, THE SYSTEM SHALL leave any existing `open_requests.csv` unchanged (it writes the file only after every page succeeded).
- **FR8** (S7) THE SYSTEM SHALL ship automated tests for the expected CSV and for page 2 returning 503, runnable with one command.
- **FR9** (S8) THE SYSTEM SHALL include a README with the exact commands to run the script and the tests.
- **FR10** (S9, gated) THE README SHALL contain a 3 to 5 sentence note naming the AI tool, one prompt used, and one suggestion changed, rejected or verified and how it was checked.

## 6. Non-Functional Requirements

- **NFR1** (S8) Python 3 standard library only, so the exact commands need no install step.
- **NFR2** (time limit line) The build must fit one 60 minute session: one script file, one test file, one README.

## 7. Acceptance Criteria

| AC | Given / When / Then | FRs |
|---|---|---|
| AC1 | Given the two mock pages, when the script runs, then `open_requests.csv` is exactly `id,title`, `R1,Check meter`, `R3,"Review pump, then log"` (one per line, trailing newline) and the exit code is 0. | FR1 to FR5 |
| AC2 | Given page 2 returns 503, when the script runs, then stderr names `/requests?page=2` and `503`, and the exit code is nonzero. | FR6 |
| AC3 | Given an existing `open_requests.csv` with known content and page 2 returning 503, when the script runs, then the file content is byte-identical afterwards. | FR7 |
| AC4 | Given items with statuses `open`, `Open`, `closed`, and an id that is first `closed` then `open` then `open` again with another title, when processed, then only the exact-`open` items remain, the first open occurrence is kept, and order is first-seen. | FR3, FR4 |
| AC5 | Given the README, when its run and test commands are executed from the project folder, then they work as written. | FR9 |

AC5 is checked by running the commands once (task 4.1) rather than by an automated test; documentation text has no useful automated check. FR10 has no AC: it is a text deliverable reviewed by reading (gated task 5.1).

## 8. Open Questions

- **OQ1** Python or JavaScript/TypeScript? The source allows either. Default: Python 3, standard library. Blocks nothing.
- **OQ2** CSV line ending. Default: `\n`. Blocks nothing; one constant if changed.
- **OQ3** Output location. Default: `open_requests.csv` in the current working directory.
- **OQ4** Which AI tool and which prompt go in the note (S9). Default: left to the session; the note is written after the work. Blocks task 5.1 only.

## 9. Out of scope (not planned)

One line each, no FR, task or estimate:

- Retries, timeouts, backoff (came up: real APIs flake; the source says fail on non-200).
- Real HTTP client (`urllib`/`requests`) (NG3).
- Command-line flags such as `--output` (common default; not asked).
- Guard against a `next` loop (defensive; mock data has none).
- Validation of malformed records or missing keys (defensive; not asked).
- Trimming or case-folding `status` (the source says "exactly").
- Temp-file-and-rename atomic write (FR7 is met by writing only after all pages succeed).
- CSV formula-injection escaping of titles starting with `=` (security idea; not asked).
- Lint, type checks, CI config, packaging (good practice; not asked).
