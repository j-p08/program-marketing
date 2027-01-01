# Test report

- **Task:** 5, Make the flyer (reopened for "call PCC" and the new headline)
- **Try:** 1 out of 3
- **Date:** January 1, 2027

**In short:** Escalate. I found nothing to fix on the new flyer, and all 91 tests pass. But a person needs to check a printed copy and scan the QR code with a phone. Nobody has done either for this version.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| Human gate: the user said yes before any tool was installed | Pass, not needed | The build notes say nothing was installed. I saw no sign of an install, but I can't see everything that was done on this computer. |
| `flyer.pdf` is one letter-size page, and all text is readable when printed | **Could not check** the printed copy | The PDF is 1 page, 8.5 x 11 inches. I looked at a picture of the whole page: nothing is cut off or overlapping, and all the text is easy to read. The smallest text is 12pt, and all text is at least 0.45 inch from the edges. I can't print on paper. |
| Headline, what PCC offers, the first step, and the web address | Pass | All are there. The headline is exactly "No high school diploma? A GED® can open doors." The first step is the action you chose: "Ready to start? Call PCC", with 971-722-6255 in large type. |
| Scanning the QR code with a phone opens the page | **Could not check** with a phone | Two QR readers on this Mac both read exactly https://j-p08.github.io/program-marketing/. That page opens and is identical to `index.html`. I can't use a real phone. |
| Every fact matches the web page, and the colors match `SPEC.md` | Pass | See "Fact check" below. All four `SPEC.md` colors are in the PDF. The door drawing also uses a few extra shades, and the paper is plain white. |
| Says it is a student project and has no PCC logo | Pass | The bottom note says "Student class project. Not an official Portland Community College flyer." The only pictures are the door drawing and the QR code. |

**Is the PDF built from the current `flyer.html`?** Yes. I made a fresh PDF from `flyer.html` outside the project, and pictures of the two were identical.

**Do the headline's line breaks read well?** Yes. It breaks as "No high school / diploma? A GED® can / open doors." The question runs onto the second line, but it is easy to follow.

### Fact check

I opened PCC's pages earlier today. Only the headline has changed since then, so I did not open them again.

| Fact on the flyer | Result | Source |
|---|---|---|
| A GED can open doors for people without a high school diploma | Matches in meaning. The web page says a GED "can open the door to a better job or college" and that many employers, community colleges and universities accept it in place of a diploma | `index.html` and https://www.pcc.edu/ged/ |
| PCC helps you get ready for the test, in person or online | Matches | https://www.pcc.edu/ged/ |
| Reading, writing, math, social studies and science | Matches | https://www.pcc.edu/ged/ |
| You may qualify for a class fee waiver | Matches | https://www.pcc.edu/ged/ |
| Free practice tests and free official GED tests may also be available | Matches. PCC lists these for online classes and says to ask about eligibility | https://www.pcc.edu/ged/online/ |
| Scholarship of up to $1,500 toward PCC credit classes, limited number, eligibility rules apply | Matches: "up to $1,500 over two terms", up to 16 each academic year | https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ |
| Phone 971-722-6255, shown twice, and the link that starts a call | Matches | https://www.pcc.edu/ged/ |
| The code opens a student-made web page | Matches | https://j-p08.github.io/program-marketing/ |
| GED® is a registered trademark of the American Council on Education | Matches | https://www.pcc.edu/ged/ |

The flyer says to call PCC, while step 1 on the web page is "Apply to PCC". That is your decision, so I did not count it as a mismatch. The flyer never calls phoning a "first step".

### "Never" rules

I found no invented facts, PCC logo, personal details, passwords, or API keys in `flyer.html` or `flyer.pdf`.

## Tests I ran

Before I changed any tests, 89 of 91 passed. The two failures were the ones the Builder reported. Both happened only because they expected the old headline.

After my changes, **all 91 tests passed.**

| Test | New or old | Result |
|---|---|---|
| `tests/test_task1_facts.py` (13 tests) | Old | All passed |
| `tests/test_task2_page.py` (19 tests) | Old | All passed |
| `tests/test_task3_online.py` (4 tests) | Old | All passed |
| `tests/test_task4_readers.py` (7 tests) | Old | All passed |
| `tests/test_task5_flyer.py` (15 tests, for this task) | 11 old, 2 updated, 2 added earlier today | All passed |
| `tests/test_task6_posts.py` (18 tests) | Old | All passed |
| `tests/test_task7_script.py` (15 tests) | Old | All passed |

### Test changes, all in `tests/test_task5_flyer.py`

None of these are committed yet, so today's earlier changes are listed too. Nothing else was loosened.

| Test | Change | Reason |
|---|---|---|
| `test_headline_offer_first_step_and_address` | **Now:** the main headline must be exactly the new one, and it must come first on the page. **Earlier today:** expects "Ready to start? Call PCC" and the number instead of "First step: Apply to PCC" | The user's new headline, and the choice to call |
| `test_facts_are_on_both_flyer_and_web_page` | **Now:** the new headline is not on the web page word for word, so the test checks that three sentences backing it up are on the page. One is the old headline. **Earlier today:** expects "Call PCC" instead of "Apply to PCC" | Same decisions |
| `test_box_says_to_call_pcc` | Added earlier today. Checks the box's heading, the exact number and its call link, and allows no other phone number | The choice to call |
| `test_does_not_say_to_apply_to_pcc_or_call_it_a_step` | Added earlier today. "Apply" is allowed only in the scholarship sentences, and "first step" and "step 1" are not allowed | The choice to call |

I also updated the notes at the top of the file. I tried the headline test on a copy that said "will open doors" instead of "can open doors", and it caught the change.

## What to fix

Nothing.

## Needs a person

Please use the new `flyer.pdf`, with the headline "No high school diploma? A GED® can open doors."

1. **Print it.** Print one copy at 100% ("Actual size"). Check that nothing is cut off and that you can read all the text, including the small note at the bottom.
2. **Scan it.** Point your phone camera at the QR code on the printed copy. It should open https://j-p08.github.io/program-marketing/.

Then tell the team lead what you saw for each one.

## Other notes

These did not affect the verdict.

- **"Details were checked in December 2026."** This is still true, and the details still match today. Changing the date is optional, but decide before you print.
- **Mixed messages.** The flyer says to call, but the web page it opens says step 1 is to apply. The video script also still says to apply.
- **Callers in January.** PCC is closed through January 3, 2027, and the last intake session it lists was December 9, 2026. I did not call the number or find its hours.
- **The name GED®.** PCC's website says it "may not be used without permission". This is still open question 5 in `work/status.md`. Ask your teacher before handing out many copies.

## Verdict

Escalate. Everything I could check is right, and all 91 tests pass. The printed copy and the phone scan of this version need a person.
