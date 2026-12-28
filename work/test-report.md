# Test report

- **Task:** 2, Check the page's links, look, and phone layout (new round, after the user's decisions)
- **Try:** 1 out of 3
- **Date:** December 28, 2026

**In short:** Pass. Every Done means point is met and all 84 tests pass. No agent has seen the BLS page. That one link rests on your own check from December 26, 2026, which you said counts for this round.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| All five page parts are there | Pass | Headline and pitch, "What PCC offers" with "Help with costs", four steps, two buttons to PCC's GED page, and three cost questions with answers. |
| Every web link opens the right page, and the phone and email links are right | Pass, with BLS checked by the user | I checked every link except BLS. See "Links" below. |
| At 375 pixels wide: readable, nothing cut off, no sideways scrolling | Pass | The content is exactly 375 wide, and the page did not move when I tried to scroll sideways. Nothing is cut off or overlapping. The smallest text is 15px. I also looked at pictures of the whole page. |
| Main colors are the four in `SPEC.md`, and text is easy to read | Pass | All four color codes match. Every text and background pair has enough contrast. See "Contrast" below. |
| One HTML file with its CSS inside it | Pass | There is one style block in `index.html`. Chrome loaded that file and nothing else. |
| Says it is a student project, no PCC logo, no form | Pass | The student note is at the top and bottom. There are no image files, forms, or input boxes. The only picture is the door drawing, which is not PCC's logo. |

### Links

| Link | Result |
|---|---|
| https://www.pcc.edu/ged/ (used three times) | Opened: "Adult Education & GED Test Prep at PCC" |
| https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ | Opened: "PCC GED Completer scholarship" |
| https://connect.pcc.edu/portal/app_login | Opened: "Panther Portal Login Page". PCC's GED page uses the same link. |
| https://www.pcc.edu/testing/casas-placement-testing/ | Opened: "CASAS placement testing" |
| https://www.bls.gov/careeroutlook/2026/data-on-display/education-pays.htm | **Checked by the user, not by an agent.** BLS refused my request again (error 403), and I did not try to get around it. |
| Phone, 971-722-6255 | Matches PCC's GED page. I did not call. |
| Email, ged-group@pcc.edu | Matches PCC's GED page. I did not email. |

**About the BLS link:** the build notes say you clicked it on December 26, 2026 and it opened the page with the pay numbers. `work/status.md` records that you count that check for this round. The link's address is the same in every saved version of the page.

### Contrast

Normal text needs at least 4.5 to 1. Large text needs at least 3 to 1.

| Colors | Contrast | Where |
|---|---|---|
| White and navy | 11.47 | Normal and large text |
| Gray and white | 6.71 | Normal and large text |
| White and turquoise | 3.69 | Large text only, 24px or bigger |

The buttons also pass when the mouse is over them.

### Is the page unchanged?

Yes. Git shows that `index.html` is the same as the last saved version, and the same as the version saved when Task 2 was first finished (`aa27c1d`).

### "Never" rules

I found none broken on the page: no PCC logo, private personal information, passwords, or API keys. Today's Task 1 fact tests pass too.

## Tests I ran

I ran all 84 tests: **84 passed and 0 failed.** I ran the seven test files at the same time. No test was changed, skipped, or removed.

| Test | New or old | Result |
|---|---|---|
| `tests/test_task1_facts.py` (13 tests) | Old | All passed |
| `tests/test_task2_page.py` (19 tests) | Written for this task in the last report, unchanged | All passed. It does not check what the BLS link opens. |
| `tests/test_task3_online.py` (4 tests) | Old | All passed |
| `tests/test_task4_readers.py` (7 tests) | Old | All passed |
| `tests/test_task5_flyer.py` (13 tests) | Old | All passed |
| `tests/test_task6_posts.py` (13 tests) | Old | All passed |
| `tests/test_task7_script.py` (15 tests) | Old | All passed |

**The 5 tests that failed last time now pass**, because the page is online again. I opened https://j-p08.github.io/program-marketing/ myself. It loaded without signing in, and it is identical to `index.html`.

## What to fix

Nothing.

## Needs a person

Nothing to check. The task still needs your approval before it is marked done and committed.

## Other notes

These did not affect the verdict.

- **One word on its own line.** At 375 pixels, "$44 each, or $176 for all four" leaves "four" alone on a second line. It is easy to read.
- **Not tested on a real phone or in Safari.** I used Chrome on this computer, set to phone size. The page also passed at 320, 414, 768, and 1280 pixels, and at 375 in Arial, for phones without the page's first font.
- **For the team lead:** two lines in `work/status.md` are out of date now that the page is online. One is the item under "Waiting for my approval" that calls the GitHub project private. The other is open question 6, about the page being offline.

## Verdict

Pass. Every Done means point is met, all 84 tests pass, and I found no broken "Never" rule. The BLS link rests on the user's own check, which the user said counts for this round.
