# Open requests CSV export: Estimate

Status: Implemented 2026-12-09 (estimate unchanged; gated task 5.1 was completed afterwards). Files: [requirements.md](requirements.md) · [design.md](design.md) · [tasks.md](tasks.md) · [README.md](README.md)

**Headline: 2.5 days AI-assisted (story points). Manual reference: 3.0 days.** Gated work is extra: 0.25 day either way.

## Unit and assumptions

- 1 story point = 1 working day of one developer, 8 hours, including that item's tests and review fixes. Half-day steps, nothing below 0.25.
- One developer, Claude Code assumed. Hours per day: 8 (no hours-per-day note found in a project `CLAUDE.md`, `CLAUDE.local.md` or project memory; none exists).
- Open-question defaults assumed: Python (OQ1), `\n` line ending (OQ2), output in the working directory (OQ3).
- Excluded as out of scope: everything in requirements section 9. Not counted: the screen recording, the submission message and the upload (NG1, NG2).
- Judgment from the spec as read on 2026-12-09; there is no code to check, so all items are priced as new work from the spec alone. The 20% rule for unchecked pricing is not applied: there is nothing to check, and the work is small and fully specified, so contingency stays 15%.
- Caveat: the 0.25 day floor overstates a task this small. The real session target is 60 minutes; with AI the build itself is about 30 to 45 minutes.

## Scopes side by side

| Scope | AI-assisted days | Manual days | Weeks, 1 dev (AI / manual) | Weeks, 2 devs, about (AI / manual) |
|---|---|---|---|---|
| Full (ungated), with contingency | 2.5 | 3.0 | 0.5 / 0.6 | 0.3 / 0.35 |
| Gated (task 5.1), no contingency | 0.25 | 0.25 | 0.05 / 0.05 | not split |
| MVP | not produced: the full total is under 40 days | | | |

Two developers: days / 2 plus about 15% coordination loss; a plan this small is not worth splitting.

## Estimate by task section

| Section | Work (manual / AI days) | AI days | Manual days |
|---|---|---|---|
| 0 Pre-flight | 0.1 (0.25 / 0.25) | 0.25 | 0.25 |
| 1 Script and logic tests | 1.1 (0.5 / 0.25), 1.2 (0.25 / 0.25), 1.3 (0.25 / 0.25), 1.4 (0.5 / 0.25) | 1.0 | 1.5 |
| 2 QA checks | 2.1 (0.25 / 0.25), 2.2 (0.25 / 0.25) | 0.5 | 0.5 |
| 3 Docs | 3.1 (0.25 / 0.25) | 0.25 | 0.25 |
| 4 Verification | 4.1 (0.25 / 0.25) | 0.25 | 0.25 |
| **Subtotal (ungated)** | | **2.25** | **2.75** |
| Contingency 15% | | 0.34 | 0.41 |
| **Total, rounded to 0.5** | | **2.5** | **3.0** |
| 5 Gated | 5.1 (0.25 / 0.25) | 0.25 | 0.25 |

## AI-assisted detail

| Task | Manual | Factor | AI (rounded up to 0.25) | Reason |
|---|---|---|---|---|
| 0.1 | 0.25 | 0.5 | 0.25 | pre-flight; 0.125 rounds up |
| 1.1 | 0.5 | 0.5 | 0.25 | new code with tests |
| 1.2 | 0.25 | 0.5 | 0.25 | 0.125 rounds up |
| 1.3 | 0.25 | 0.5 | 0.25 | 0.125 rounds up |
| 1.4 | 0.5 | 0.5 | 0.25 | new code with tests |
| 2.1 | 0.25 | 0.5 | 0.25 | boilerplate tests |
| 2.2 | 0.25 | 0.5 | 0.25 | boilerplate tests |
| 3.1 | 0.25 | 0.5 | 0.25 | docs |
| 4.1 | 0.25 | 1.0 | 0.25 | a human runs the commands |
| **Sum** | **2.75** | | **2.25** | |
| 5.1 (gated) | 0.25 | 1.0 | 0.25 | needs the real session |

Factors are assumptions; re-check them after section 1.

What does not get faster: reading the generated code against the source rules (FR3, FR4), running the README commands (4.1), and writing the AI note from the real session (5.1).

Manual against AI: ungated total 3.0 against 2.5 days; the saving is small because most items already sit at the 0.25 floor.

## Reading the numbers

Largest section: 1 (script and logic tests), 1.0 AI / 1.5 manual days. No split for two developers.

## What would change the estimate

| If | Then |
|---|---|
| JS/TS chosen instead of Python (OQ1) | +0.25 to +0.5 day (test runner setup) |
| Reviewer wants CRLF (OQ2) | +0 (one constant) |
| Out-of-scope items return: retries, `--output` flag, `next` loop guard, validation | about +0.25 day each |
| A real HTTP client replaces the mock (NG3) | +0.5 day |

## Not counted

The recording, its upload and link test, the submission message and the elapsed-time note (NG1, NG2); any wait for answers to OQ4.
