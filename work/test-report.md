# Test report

- **Task:** 3, Put the page online (new round)
- **Try:** 1 out of 3
- **Date:** December 28, 2026

**In short:** Pass. The page is online, opens without signing in, and is identical to the version that passed Task 2. I can't see the chat, so the point about your yes rests on the team lead's record.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| Human gate: the user said yes before anything was uploaded, made public, or turned on | Pass, based on the team lead's record | The team lead says you answered "Yes, go online" before the project was made public, and `work/status.md` records it. See "The order of events" below. |
| If GitHub Pages was too hard, the user was asked before switching to Google Sites | Pass | Not needed. GitHub Pages worked, and the team lead says Google Sites was never used. |
| The page opens in a private browser window without signing in | Pass | It opened in a private (incognito) Chrome window with a new, empty profile, run by a command. I looked at a picture of the top part. It also opened with `curl`: code 200, no redirects. |
| The online page shows the same words as the version that passed Task 2 | Pass | The online page, today's `index.html`, and the approved version (`aa27c1d`) are identical, byte for byte. |
| The final web address is in `work/build-notes.md` | Pass | https://j-p08.github.io/program-marketing/ is there. GitHub gives the same address for the page. |

### The order of events

- **What the record says:** `work/status.md` lists the team lead asking for your yes with nothing on GitHub changed, then your yes, then the project going public.
- **What GitHub shows:** today's page builds started at 8:41 AM Pacific, and the page was ready about a minute later. The last upload was on December 26, so nothing was uploaded for this task.
- **What I can't prove:** the record doesn't give the time of your yes. GitHub's times fit the record, but they don't prove the order.

### Are the notes right about what is public?

Yes. I checked these points without signing in, or with read-only GitHub commands:

- The project is public. Its newest commit is `0510e24`, from December 26.
- It has 12 files and 21 commits, as the notes say.
- The 14 newer commits are not on GitHub. `a3218ca` and `713223a` both give a 404 "not found". So do the flyer, posts, video script, reader questions, and Task 3 test file at the web address.
- All seven `.md` files outside `.claude/` also open at the web address, not only the two the notes name.

### Private information

I searched every version of the 12 public files, plus all 21 commit messages. I found nothing private:

- **Passwords and keys:** none found. The search looks for common patterns, so it can't prove there are none.
- **Names:** this computer's username and the full name on its account do not appear.
- **Contacts:** the files have only PCC's public GED phone number and email.
- **Commits:** each one shows the GitHub username `j-p08`, a GitHub "noreply" address, and a date and time with the US Pacific time zone. The messages also have Anthropic's "noreply" address.

I found no other broken "Never" rule. The page is unchanged, so the Task 2 result about PCC's logo still holds.

## Tests I ran

I ran all 84 tests: **84 passed and 0 failed.** I ran the seven test files at the same time. No test was added, changed, skipped, or removed.

| Test | New or old | Result |
|---|---|---|
| `tests/test_task1_facts.py` (13 tests) | Old | All passed |
| `tests/test_task2_page.py` (19 tests) | Old | All passed |
| `tests/test_task3_online.py` (4 tests, for this task) | Old | All passed |
| `tests/test_task4_readers.py` (7 tests) | Old | All passed |
| `tests/test_task5_flyer.py` (13 tests) | Old | All passed |
| `tests/test_task6_posts.py` (13 tests) | Old | All passed |
| `tests/test_task7_script.py` (15 tests) | Old | All passed |

The Task 3 tests already cover everything code can check for this task, so I added none. I also pointed a temporary copy of the "same words" test at the first version of the page, to make sure it can fail. It did.

## What to fix

Nothing.

## Needs a person

Nothing to check. The task still needs your approval before it is marked done and committed.

## Other notes

These did not affect the verdict.

- **Not tested on a real phone or in Safari.** The live page is the same file that passed the phone-size checks in Task 2.
- **An odd date on GitHub:** its event list shows two "made public" events, both dated December 23, at the exact time the project was created. The project has been made public twice, on December 27 and 28, so GitHub probably reuses the creation date. I can't prove this.
- **Earlier uploads:** the uploads from December 23 to 26 came before this task. I did not check whether you said yes to each one.
- **The public work files are old.** The public `work/status.md` still says Task 3 has not started. That will stay until you choose to upload the newer commits.

## Verdict

Pass. Every Done means point is met, all 84 tests pass, and I found no broken "Never" rule. The human gate point rests on the team lead's record of your yes, and GitHub's times fit it.
