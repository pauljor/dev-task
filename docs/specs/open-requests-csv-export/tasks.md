# Open requests CSV export: Tasks

Status: Implemented 2026-12-09. Files: [requirements.md](requirements.md) · [design.md](design.md) · [estimate.md](estimate.md)

Legend: `[backend]` script and its unit tests (backend-engineer) · `[qa]` the submission checks (qa-engineer) · `[docs]` README work (main session). No `{review: ...}` marks: no data, security or dependency surface; every task gets the general `code-reviewer` pass.

Commands (no `CLAUDE.md` exists, so these come from the design): run `python open_requests.py`; test `python -m unittest -v`. Branch convention: the folder is not a git repository; if one is created, work on a feature branch off `main` and do not push without being asked.

## 0. Pre-flight

- [x] 0.1 [backend] Confirm `python --version` is 3.x and `python -m unittest` runs in the project folder (green baseline: "Ran 0 tests") (NFR1, D1, D7)

## 1. Script and logic tests

- [x] 1.1 [backend] In `open_requests.py`: add `MOCK_API` with the two source pages, `mock_get(path)` (404 for unknown paths), `PageError`, and the page-walking loop of `collect_open` (no filtering yet: collect all items). In `test_open_requests.py`: `PaginationTests` (FR1, FR2, S1, S6, D3)
- [x] 1.2 [backend] In `collect_open`: keep only status exactly `open`; dedupe by id with a seen-set fed only by kept items; keep first-seen order. Tests `FilterTests` (FR3, FR4, AC4, S2, S3, D5)
- [x] 1.3 [backend] Add `write_csv(rows, path)` with `csv.writer`, header `id,title`, `lineterminator="\n"`, UTF-8. Test `CsvTests` (FR5, S4, D6)
- [x] 1.4 [backend] Raise `PageError(path, status)` on non-200 in `collect_open`; add `main(get, out_path)` that catches it, prints `ERROR: GET <path> returned HTTP <status>` to stderr, returns 1; otherwise writes the CSV after all pages and returns 0; add `if __name__ == "__main__": sys.exit(main())`. Test `ErrorTests` (FR5, FR6, FR7, S5, D2, D4)

## 2. QA checks

Environment for all: Python 3, project folder, no network, no install. Run: `python -m unittest test_checks -v`.

- [x] 2.1 [qa] `test_checks.py::CheckTests::test_expected_csv`: run `main()` into a temp directory, assert exit 0 and the file text equals `id,title\nR1,Check meter\nR3,"Review pump, then log"\n` (AC1, FR8, S7)
- [x] 2.2 [qa] `test_checks.py::CheckTests::test_page2_503_reports_and_exits_nonzero` and `::test_page2_503_leaves_existing_csv_untouched`: use a `get` returning real page 1 and `(503, {})` for `/requests?page=2`; capture stderr; assert exit 1, stderr contains `/requests?page=2` and `503`, and a pre-written CSV is byte-identical (AC2, AC3, FR8, S7)

## 3. Docs

- [x] 3.1 [docs] `README.md`: one-paragraph purpose, the run command, the test command (full suite and each check), expected CSV, expected failure message (FR9, AC5, S8)

## 4. Verification

- [x] 4.1 [backend] Run `python -m unittest -v` (all pass); run `python open_requests.py` and compare `open_requests.csv` with the expected text; execute each README command as written (FR8, FR9, AC1 to AC5)

## 5. Gated (waits on OQ4: the real AI session)

- [x] 5.1 [docs] Add the 3 to 5 sentence AI note to `README.md`: tool name, one real prompt used, one suggestion changed, rejected or verified and how it was checked (FR10, S9). Do not invent the prompt or the check.

## Definition of Done

- [x] All tests pass with `python -m unittest -v`.
- [x] AC1 to AC5 hold; the README commands work as written.
- [x] No file in the project is outside the layout in design.md section 1 (plus `open_requests.csv` as the output).
- [x] Gated 5.1 done after the session. Recording and submission message handled by the candidate (NG1, NG2).
