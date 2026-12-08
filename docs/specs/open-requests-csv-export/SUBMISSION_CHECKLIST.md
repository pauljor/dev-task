# Submission checklist

Source: `Junior_Software_Developer_Test_Task.pdf`, sections "Record your work" and "What to submit".

## 1. Code, as a Git repository or ZIP
- [x] The script, `open_requests.py`.
- [x] The automated tests, `test_open_requests.py` and `test_checks.py`.
- [x] A short `README.md`.
- [x] The repository is accessible to the hiring team (public or shared), or the ZIP opens cleanly.
- [x] No personal data or credentials are in the repo.

## 2. README contents
- [x] The exact command to run the script: `python open_requests.py`.
- [x] The exact command to run the checks: `python -m unittest -v`.
- [x] The expected CSV output.
- [x] The expected failure message and the nonzero exit code.
- [x] The AI note (see section 4).

## 3. Two repeatable checks
- [x] **Check 1 (expected CSV):** the output is exactly `id,title`, then `R1,Check meter`, then `R3,"Review pump, then log"`.
- [x] **Check 2 (page 2 returns HTTP 503):** stderr names `/requests?page=2` and `503`, the exit code is nonzero, and an existing CSV is unchanged.
- [x] Both checks run as automated tests. If you use manual steps instead, give the exact steps and expected results.

## 4. AI assistant note (3 to 5 sentences)
- [x] The tool name.
- [x] One prompt you actually used.
- [x] One suggestion you changed, rejected or verified.
- [x] How you checked it.

## 5. Screen recording
- [x] One continuous recording, with no pauses, cuts or speed changes.
- [x] Started before planning, prompting AI or writing code.
- [x] A 60-minute countdown or elapsed timer is visible at the start and at the end.
- [x] It shows your editor, terminal, AI tool, tests and README.
- [x] Work stops at 60 minutes. If you finish early, stop the recording then. If the work is incomplete, use the remaining time to note what works and what you'd do next.
- [x] Personal tabs, notifications and credentials are kept off-screen.
- [x] Uploaded to Google Drive, Loom or similar, with a view-only link.
- [x] You opened the link yourself (ideally logged out) to confirm it works.

## 6. Submission message
- [x] The repository link or the ZIP.
- [x] The recording link.
- [x] Your elapsed work time in minutes and seconds.
- [x] The AI note, if you did not put it in the README.

## Final check before sending
- [x] Run the README commands from a clean copy of the project, and they work as written.
- [x] `open_requests.csv` matches the expected content.
- [x] All work stopped at 60 minutes. Uploading the video and sending the submission afterwards is allowed.
