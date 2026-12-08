# Open requests CSV export

Reads a paginated mock `GET /requests` API (a local function, no network), keeps the requests whose status is exactly `open`, and writes them to `open_requests.csv` with columns `id,title`. It starts at `/requests` and follows `next` until it is null. If an id appears more than once as `open`, the first occurrence is kept, in first-seen order.

Requires Python 3 (standard library only, nothing to install). Use `python3` instead of `python` if `python` is not found.

## Run

```
python open_requests.py
```

Writes `open_requests.csv` in the current folder and exits with code 0. Expected file:

```
id,title
R1,Check meter
R3,"Review pump, then log"
```

If any page returns a status other than 200, nothing is written, an existing `open_requests.csv` is left as it was, the failing path and status go to stderr, and the exit code is 1. For example, with page 2 returning 503:

```
ERROR: GET /requests?page=2 returned HTTP 503
```

## Checks

All tests:

```
python -m unittest -v
```

The two submission checks only:

```
python -m unittest test_checks -v
```

- `test_expected_csv`: the CSV above is produced and the exit code is 0.
- `test_page2_503_reports_and_exits_nonzero`: page 2 returning 503 gives the error message above and a nonzero exit code.
- `test_page2_503_leaves_existing_csv_untouched`: with page 2 returning 503, an existing CSV is byte-identical afterwards.

## Files

- `open_requests.py`: the script (mock API, page walk, filter and dedupe, CSV writer, `main`).
- `test_open_requests.py`: logic tests.
- `test_checks.py`: the two checks above.

## AI assistant note

I used Claude Code in the CLI alongside VS Code (model `claude-sonnet-5-5`). One prompt I used was `/spec-plan D:\_GITHUB\developer-task\Junior_Software_Developer_Test_Task.pdf`, which turned the task into a spec with requirements, a design and a task list. I verified the generated code by checking that its tests really catch mistakes: the tests failed first while the script did not exist, then I temporarily made the status filter case-insensitive and removed the id dedupe. The tests failed in both cases (1 and 2 failures), and after I restored the code all 9 passed with `python -m unittest -v`.
