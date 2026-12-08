# Open requests CSV export (spec)

Source: `Junior_Software_Developer_Test_Task.pdf`. Developer: TBD (the candidate).

## Reading order

1. [requirements.md](requirements.md): what and why, source trace, FR1 to FR10, AC1 to AC5, open questions, ideas left out of scope.
2. [design.md](design.md): decisions D1 to D7, data flow, component contracts, test map.
3. [tasks.md](tasks.md): ordered checklist with owner tags, QA checks, one gated task.
4. [estimate.md](estimate.md): days, AI-assisted and manual.
5. [open-requests-csv-export-how-it-works.html](open-requests-csv-export-how-it-works.html): diagram page of the flow.

## Summary

A small Python script (standard library only) reads the two-page mock `/requests` API by following `next` until it is null, keeps records whose status is exactly `open`, keeps the first open occurrence of each id in first-seen order, and writes `open_requests.csv` with `id,title`. If any page returns a non-200 status it prints the failing path and status to stderr, exits with code 1 and leaves any existing CSV untouched. Two automated checks cover the expected CSV and page 2 returning 503.

## Estimate

2.5 days AI-assisted (story points), 3.0 days manual reference; about 0.5 and 0.6 calendar weeks at 8 hours a day. Gated AI note: +0.25 day.

## AI assistant note

I used Claude Code in the CLI alongside VS Code (model `claude-sonnet-5-5`). One prompt I used was `/spec-plan D:\_GITHUB\developer-task\Junior_Software_Developer_Test_Task.pdf`, which turned the task into a spec with requirements, a design and a task list. I verified the generated code by checking that its tests really catch mistakes: the tests failed first while the script did not exist, then I temporarily made the status filter case-insensitive and removed the id dedupe. The tests failed in both cases (1 and 2 failures), and after I restored the code all 9 passed with `python -m unittest -v`.

## Status

Implemented 2026-12-09. All tasks done, including 5.1 (AI note); 9 tests pass.
