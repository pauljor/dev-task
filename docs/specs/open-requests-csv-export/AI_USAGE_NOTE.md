# AI usage record (OQ4, task 5.1)

Status: Draft. Covers the planning part of the session only. The script, tests and README did not exist when this was written, so nothing about building or running them appears here. Update section 4 after implementation.

## 1. Setup (as stated by the candidate)

- AI tool: Claude Code, used from the CLI, with VS Code as the editor.
- Model in the session: `claude-sonnet-5-5`.

## 2. What was done in the session so far

| Step | What happened |
|---|---|
| Prompt | The candidate ran `/spec-plan D:\_GITHUB\developer-task\Junior_Software_Developer_Test_Task.pdf` (a planning skill that turns a request into a spec). |
| Reading the task | The PDF viewer needed `pdftoppm`, which was missing, so the text was extracted with `pdftotext` into a scratch file and read from there. |
| Output | Six files in `docs/specs/open-requests-csv-export/`: requirements, design, tasks, estimate, a how-it-works page, a README. Then `SUBMISSION_CHECKLIST.md` on request. |
| Scope control | Each requirement was traced to a line of the task (S1 to S10). Ideas not in the task were listed as out of scope instead of planned. |

## 3. Suggestions changed, rejected or verified (real events)

- **Rejected:** a temp-file-and-rename atomic write for the CSV. It is a common safe pattern, but the task only asks that an existing CSV stay untouched on a failed page. The design instead collects every page in memory and writes the CSV last (design.md D2).
- **Rejected:** a `--fail` command-line flag to trigger the 503 case. The design passes the API function into `main()` so tests can inject a 503 without extra surface (design.md D3).
- **Changed:** a sentence in `estimate.md` about contingency was confusing, so it was rewritten to say why the 20% rule does not apply.
- **Verified:** the how-it-works page was parsed with Python's `html.parser` (every tag closes) and rendered headless in Chrome. The screenshot was inspected and showed no clipped labels.
- **Verified:** the PDF text extraction was read in full against the task; its only warning was an encoding note on bullet characters, which does not affect the requirements.

## 4. To add after implementation (do not invent)

- [ ] The prompt actually used to generate the script or tests, if it differs from section 2.
- [ ] One suggestion from the coding phase that you changed or rejected, and how you checked it (for example, a test you wrote first, or the `python -m unittest -v` result).
- [ ] Confirmation that `python -m unittest -v` passes and the CSV matches the expected content.

## 5. Draft of the README note (4 sentences, fits the 3 to 5 sentence limit)

I used Claude Code in the CLI alongside VS Code. One prompt I used was `/spec-plan D:\_GITHUB\developer-task\Junior_Software_Developer_Test_Task.pdf`, which produced a spec tracing every requirement to a line of the task. I rejected its idea of an atomic temp-file write and a `--fail` flag, and kept a simpler design that writes the CSV only after every page succeeds and injects the API function so tests can simulate a 503. I checked the generated HTML page by parsing it and viewing a rendered screenshot, and I will check the code with `python -m unittest -v`.

Edit the last clause once the tests have actually run, and replace or extend the draft with your own implementation-phase example if you have one.
