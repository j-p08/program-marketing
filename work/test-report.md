# Test report

- **Task:** 5, Make the flyer (new round)
- **Try:** 1 out of 3
- **Date:** December 30, 2026 (final verdict, after the user's answer)

**In short:** Pass. I found nothing wrong with the flyer, and all 84 tests passed. Two points rest partly on your own checks from December 27, 2026: the printed copy and the phone scan. You said today that they count for this round.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| Human gate: the user said yes before any tool was installed | Pass, not needed | The build notes say nothing was installed. The PDF's hidden details show it was made with Chrome, and this Mac can read QR codes with its built-in tools. I found no sign of an install, but I can't see everything that was done on this computer. |
| `flyer.pdf` is one letter-size page, and all text is readable when printed | Pass. The paper part rests on the user's check | It is 1 page, 8.5 x 11 inches. I looked at it in color and in gray: nothing is cut off or overlapping, and all the text is easy to read on screen. The smallest text is 12pt. I can't print a copy. The user checked a printed copy on December 27, 2026 and said it looks great. |
| Headline, what PCC offers, the first step, and the web address | Pass | All four are there. |
| Scanning the QR code with a phone opens the page | Pass. The phone part rests on the user's check | Two QR readers on this Mac both read exactly https://j-p08.github.io/program-marketing/. That address opens (code 200) and is identical to `index.html`. I can't use a real phone. The user scanned the code on December 27, 2026 and said it opened the page. |
| Every fact matches the web page, and the colors match `SPEC.md` | Pass | See "Fact check" below. All four `SPEC.md` colors are in the PDF. The door drawing also uses a few extra shades, and the paper is plain white. |
| Says it is a student project and has no PCC logo | Pass | The bottom note says "Student class project. Not an official Portland Community College flyer." The only pictures are the door drawing and the QR code. |

### Has anything changed since the user's checks?

No. `flyer.pdf`, `flyer.html`, and `index.html` are identical to the versions saved in the Task 5 commit on December 27, 2026 (`c63d4c3`). The page went offline after that, but it is back at the same address. I opened it again for this verdict, and it still matches `index.html`.

### Fact check

I opened these sources earlier today, for my first report on this try, and compared each fact with the source and with `index.html`.

| Fact on the flyer | Result | Source |
|---|---|---|
| A GED can open the door to a better job or college | Matches: PCC says many employers, community colleges and universities accept it | https://www.pcc.edu/ged/ |
| PCC helps you get ready for the test, in person or online | Matches | https://www.pcc.edu/ged/ |
| Reading, writing, math, social studies and science | Matches | https://www.pcc.edu/ged/ |
| You may qualify for a class fee waiver | Matches | https://www.pcc.edu/ged/ |
| Free practice tests and free official GED tests may be available | Matches. PCC lists these for online classes and says to ask about eligibility | https://www.pcc.edu/ged/online/ |
| Scholarship of up to $1,500 toward PCC credit classes, limited number, rules apply | Matches: "up to $1,500 over two terms", up to 16 each academic year | https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ |
| First step: Apply to PCC, online | Matches PCC's GED page, but see "PCC's pages disagree" in "Other notes" | https://www.pcc.edu/ged/ and https://connect.pcc.edu/portal/app_login |
| The web page has the application link and four steps | Matches | https://j-p08.github.io/program-marketing/ |
| Phone 971-722-6255 | Matches | https://www.pcc.edu/ged/ |
| GED® is a registered trademark of the American Council on Education | Matches | https://www.pcc.edu/ged/ |

The flyer has no GED test price or pay figures, so it needed no facts from ged.com or BLS. I did not try to open BLS.

### "Never" rules

I found no invented facts, PCC logo, personal details, passwords, or API keys in `flyer.html` or `flyer.pdf`.

## Tests I ran

I ran all 84 tests again for this verdict: **84 passed and 0 failed.** I did not add or change any. The Task 5 tests already cover what code can check.

| Test | New or old | Result |
|---|---|---|
| `tests/test_task1_facts.py` (13 tests) | Old | All passed |
| `tests/test_task2_page.py` (19 tests) | Old | All passed |
| `tests/test_task3_online.py` (4 tests) | Old | All passed |
| `tests/test_task4_readers.py` (7 tests) | Old, changed today at the user's request to skip the skill's fonts folder | All passed |
| `tests/test_task5_flyer.py` (13 tests, for this task) | Old | All passed |
| `tests/test_task6_posts.py` (13 tests) | Old | All passed |
| `tests/test_task7_script.py` (15 tests) | Old | All passed |

## What to fix

Nothing.

## Needs a person

Nothing to check. The task still needs the user's approval before it is marked done and committed.

## Other notes

These did not affect the verdict.

- **PCC's pages disagree about applying.** PCC's GED page says step 1 is "Apply to PCC" and links to the Panther Portal. The portal tells people planning to take "Community Education/non-credit" courses not to apply there, and PCC calls Adult Education "a non-credit program". The flyer follows the GED page. PCC can confirm at 971-722-6255, and it is worth asking before you hand out many copies.
- **The name GED®.** PCC's website says it "may not be used without permission". This is still open question 5 in `work/status.md`. Ask your teacher before handing out many copies.
- **Dates to know.** PCC is closed through January 3, 2027, and starts processing applications again on January 4. The last intake session PCC lists was December 9, 2026. The flyer gives no dates, so nothing on it is wrong.

## Verdict

Pass. Every Done means point is met, all 84 tests pass, and I found no broken "Never" rule. The printed copy and the phone scan rest on the user's checks from December 27, 2026, which the user said count for this round.
