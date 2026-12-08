# How to test the task

Run everything from the project folder, `D:\_GITHUB\developer-task`. Needs Python 3 only; nothing to install, no network. All commands below were run on 2026-12-09 and gave the results shown.

## 1. Automated tests (fastest)

| Goal | Command | Expected |
|---|---|---|
| Everything | `python -m unittest -v` | `Ran 9 tests ... OK` |
| The two submission checks | `python -m unittest test_checks -v` | `Ran 3 tests ... OK` |
| Logic tests only | `python -m unittest test_open_requests -v` | `Ran 6 tests ... OK` |

What each test proves:

| Test | Proves |
|---|---|
| `test_checks::test_expected_csv` | Check 1: the CSV is exactly as expected and the exit code is 0 (AC1) |
| `test_checks::test_page2_503_reports_and_exits_nonzero` | Check 2: the error names `/requests?page=2` and `503`, nonzero exit, no CSV created (AC2) |
| `test_checks::test_page2_503_leaves_existing_csv_untouched` | An existing CSV is byte-identical after a failure (AC3) |
| `test_open_requests::PaginationTests` | `/requests` then `/requests?page=2` are requested, then it stops; the mock returns status and JSON (FR1, FR2) |
| `test_open_requests::FilterTests` | Only exact `open` is kept (`Open`, `open ` and `closed` are not); first open occurrence of an id wins; order is first-seen (FR3, FR4, AC4) |
| `test_open_requests::CsvTests` | Header, rows, and quoting of a title with a comma (FR5) |
| `test_open_requests::ErrorTests` | A non-200 page raises an error carrying the path and status (FR6) |

Count note: `test_open_requests` has 6 tests (2 pagination, 2 filter, 1 CSV, 1 error) and `test_checks` has 3, so the full run is 9.

## 2. Manual check 1: expected CSV

1. Delete any old output: `del open_requests.csv` (PowerShell or cmd) or `rm -f open_requests.csv` (Git Bash).
2. Run: `python open_requests.py`
3. Expected: no output, exit code 0 (`echo $?` in Git Bash, `echo %ERRORLEVEL%` in cmd, `$LASTEXITCODE` in PowerShell).
4. Open `open_requests.csv`. Expected content, exactly:

```
id,title
R1,Check meter
R3,"Review pump, then log"
```

What to look for: `R1` shows `Check meter` (the first open occurrence, not `Updated title`); `R2` is absent (closed); the title with a comma is in quotes.

## 3. Manual check 2: page 2 returns HTTP 503

The script has no switch for failures (by design), so these steps replace the mock for one run with a one-line function. Git Bash or any shell:

1. Create a known CSV first: `python open_requests.py`
2. Run the failing case:

```
python -c "import sys, open_requests as m; get = lambda p: (503, {}) if p == '/requests?page=2' else m.mock_get(p); sys.exit(m.main(get=get))"
```

3. Expected:
   - stderr shows `ERROR: GET /requests?page=2 returned HTTP 503`
   - exit code is 1 (nonzero)
   - `open_requests.csv` still has the content from step 1, unchanged.

Optional variants (same command, change the lambda):

| Variant | Lambda | Expected |
|---|---|---|
| No CSV exists beforehand | delete the CSV first, then run the 503 command | the same error and exit 1; no `open_requests.csv` is created |
| First page fails | `lambda p: (500, {})` | `ERROR: GET /requests returned HTTP 500`, exit 1 |

## 4. Quick edge-case probe (optional)

To see the filter and dedupe rules on your own data, run the script's function with a custom page:

```
python -c "import open_requests as m; page = {'/requests': (200, {'items': [{'id':'X','title':'closed first','status':'closed'},{'id':'X','title':'first open','status':'open'},{'id':'X','title':'second open','status':'open'},{'id':'Y','title':'Capital','status':'Open'}], 'next': None})}; print(m.collect_open(lambda p: page[p]))"
```

Expected: `[{'id': 'X', 'title': 'first open'}]` (the closed `X` does not count, the second open `X` is dropped, `Open` with a capital is not `open`).

## 5. Sign-off

- [ ] `python -m unittest -v` passes (9 tests)
- [ ] Manual check 1 gives the exact CSV above and exit 0
- [ ] Manual check 2 gives the 503 message, exit 1, and an unchanged CSV
- [ ] The README commands work as written
