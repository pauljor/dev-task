# Submission checklist

Source: `Junior_Software_Developer_Test_Task.pdf`, sections "Record your work" and "What to submit".

## 1. Code, as a Git repository or ZIP
- [ ] The script, `open_requests.py`.
- [ ] The automated tests, `test_open_requests.py` and `test_checks.py`.
- [ ] A short `README.md`.
- [ ] The repository is accessible to the hiring team (public or shared), or the ZIP opens cleanly.
- [ ] No personal data or credentials are in the repo.

## 2. README contents
- [ ] The exact command to run the script: `python open_requests.py`.
- [ ] The exact command to run the checks: `python -m unittest -v`.
- [ ] The expected CSV output.
- [ ] The expected failure message and the nonzero exit code.
- [ ] The AI note (see section 4).

## 3. Two repeatable checks
- [ ] **Check 1 (expected CSV):** the output is exactly `id,title`, then `R1,Check meter`, then `R3,"Review pump, then log"`.
- [ ] **Check 2 (page 2 returns HTTP 503):** stderr names `/requests?page=2` and `503`, the exit code is nonzero, and an existing CSV is unchanged.
- [ ] Both checks run as automated tests. If you use manual steps instead, give the exact steps and expected results.

## 4. AI assistant note (3 to 5 sentences)
- [ ] The tool name.
- [ ] One prompt you actually used.
- [ ] One suggestion you changed, rejected or verified.
- [ ] How you checked it.

## 5. Screen recording
- [ ] One continuous recording, with no pauses, cuts or speed changes.
- [ ] Started before planning, prompting AI or writing code.
- [ ] A 60-minute countdown or elapsed timer is visible at the start and at the end.
- [ ] It shows your editor, terminal, AI tool, tests and README.
- [ ] Work stops at 60 minutes. If you finish early, stop the recording then. If the work is incomplete, use the remaining time to note what works and what you'd do next.
- [ ] Personal tabs, notifications and credentials are kept off-screen.
- [ ] Uploaded to Google Drive, Loom or similar, with a view-only link.
- [ ] You opened the link yourself (ideally logged out) to confirm it works.

## 6. Submission message
- [ ] The repository link or the ZIP.
- [ ] The recording link.
- [ ] Your elapsed work time in minutes and seconds.
- [ ] The AI note, if you did not put it in the README.

## Final check before sending
- [ ] Run the README commands from a clean copy of the project, and they work as written.
- [ ] `open_requests.csv` matches the expected content.
- [ ] All work stopped at 60 minutes. Uploading the video and sending the submission afterwards is allowed.
