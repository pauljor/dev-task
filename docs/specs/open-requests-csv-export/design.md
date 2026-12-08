# Open requests CSV export: Design

Status: Implemented 2026-12-09.
Developer: TBD (the candidate)
Files: [requirements.md](requirements.md) · [tasks.md](tasks.md) · [estimate.md](estimate.md) · [how it works](open-requests-csv-export-how-it-works.html) · [README.md](README.md)

## 1. Context

Nothing exists to extend (empty project, only the PDF). Specialist research (database, security) was skipped: there is no data store, no authentication and no personal data; the only input is hard-coded mock data. Layout, all at the project root:

```
open_requests.py        the script (mock API, fetch, filter, write, main)
test_open_requests.py   logic tests (tasks 1.1 to 1.4)
test_checks.py          the two submission checks (tasks 2.1, 2.2)
README.md               commands + AI note (tasks 3.1, 5.1)
```

## 2. Key Design Decisions

- **D1 Python 3, standard library only** (OQ1, NFR1). Rejected: JS/TS (needs Node tooling for tests, more setup in 60 minutes).
- **D2 Collect everything in memory, write the CSV last** (FR5, FR7). A failure at any page happens before any file access, so an existing CSV is untouched. Rejected: write-as-you-go (leaves partial files); temp-file-and-rename (extra mechanism the source does not ask for).
- **D3 The API is a function passed in** (`get(path) -> (status, dict)`, default `mock_get`) (FR2, FR8). Tests pass their own function (for 503), so no flags or environment switches are needed. Rejected: a `--fail` CLI flag (extra surface).
- **D4 Failure is an exception, `PageError(path, status)`**, caught once in `main`, which prints to stderr and returns 1 (FR6).
- **D5 Dedupe with a set of kept ids**; the set only receives ids of items that passed the `open` filter, so a closed item never "uses up" an id (FR3, FR4).
- **D6 `csv.writer`, `newline=""`, `lineterminator="\n"`, UTF-8** (FR5, OQ2).
- **D7 `unittest`, not pytest** (NFR1, FR8): `python -m unittest -v` needs no install.

## 3. Architecture and data flow

```
main() -> collect_open(get) -> loop: path = "/requests"
                                 get(path) -> (status, body)
                                 status != 200 ? raise PageError(path,status)
                                 for item in body["items"]:
                                     status == "open" and id not seen -> keep
                                 path = body["next"]  (None ends the loop)
       -> rows (list of {id,title}, first-seen order)
       -> write_csv(rows, "open_requests.csv")  -> exit 0
 PageError -> stderr "ERROR: GET <path> returned HTTP <status>" -> exit 1 (no file access)
```

## 4. Components and interfaces

| Name | Contract | FR |
|---|---|---|
| `MOCK_API` | dict path -> `(status, body)` with the two source pages | FR2 |
| `mock_get(path)` | returns `MOCK_API[path]`, else `(404, {})` | FR2 |
| `class PageError(Exception)` | attributes `path`, `status` | FR6 |
| `collect_open(get=mock_get, start="/requests")` | returns list of `{"id","title"}`; raises `PageError` on non-200 | FR1, FR3, FR4, FR6 |
| `write_csv(rows, path)` | writes header `id,title` and rows | FR5 |
| `main(get=mock_get, out_path="open_requests.csv")` | returns exit code 0 or 1; `sys.exit(main())` under `__main__` | FR5, FR6, FR7 |

## 5. Data model and migrations

None. No database. Output file format: UTF-8, header `id,title`, `\n` line endings, fields quoted only when needed (`R3` title contains a comma).

## 6. Error handling and edge cases

- Non-200 on any page, including the first: FR6, FR7.
- Same id seen first as `closed`, later as `open`: the open one is kept (D5).
- Same id open twice: first wins, later title discarded (`R1` keeps `Check meter`).
- Status `Open` (capital) or `open ` (space): not kept (FR3).
- Not handled on purpose (listed in requirements section 9): malformed records, `next` loops, timeouts.

## 7. Security

No authentication, secrets, network or personal data. No `security-engineer` review needed. The CSV-injection idea is in the out-of-scope list, not designed.

## 8. Testing strategy

| Req | Test file :: name | Task |
|---|---|---|
| FR1 | `test_open_requests.py::PaginationTests::test_follows_next_until_null` (records the paths requested: `/requests`, `/requests?page=2`) | 1.1 |
| FR2 | `test_open_requests.py::PaginationTests::test_mock_get_status_and_json` (known paths and a 404 path) | 1.1 |
| FR3, AC4 | `test_open_requests.py::FilterTests::test_keeps_only_exact_open` | 1.2 |
| FR4, AC4 | `test_open_requests.py::FilterTests::test_first_open_wins_and_order_kept` (closed-then-open case included) | 1.2 |
| FR5 | `test_open_requests.py::CsvTests::test_header_rows_and_comma_quoting` | 1.3 |
| FR6 | `test_open_requests.py::ErrorTests::test_collect_raises_pageerror_with_path_and_status` | 1.4 |
| FR1 to FR5, AC1 | `test_checks.py::CheckTests::test_expected_csv` (runs `main` into a temp dir, compares the exact file text and exit 0) | 2.1 |
| FR6, AC2 | `test_checks.py::CheckTests::test_page2_503_reports_and_exits_nonzero` | 2.2 |
| FR7, AC3 | `test_checks.py::CheckTests::test_page2_503_leaves_existing_csv_untouched` | 2.2 |
| FR8 | the two files above, run by `python -m unittest -v` | 4.1 |
| FR9, AC5 | run the README commands once | 4.1 |
| FR10 | read the README note: 3 to 5 sentences, tool, prompt, one checked suggestion | 5.1 |

The 503 tests build a `get` function that returns the real page 1 and `(503, {})` for `/requests?page=2`.

## 9. Risks and rollout

- **R1** Time: 60 minute limit. Mitigation: five small tasks, one file each; AI note and README last.
- **R2** CSV newline mismatch against a reviewer's expectation (OQ2). Low; one constant.
- **R3** Tests written after code would only confirm it. Mitigation: write each test from the source examples first (the expected CSV text is in AC1).

Rollout: none. A local script, run by hand.
