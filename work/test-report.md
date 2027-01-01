# Test report

- **Task:** 2, Check the page's links, look, and phone layout (reopened to add a "Call PCC" box)
- **Try:** 1 out of 3
- **Date:** January 1, 2027

**In short:** Pass for the page on this computer. The new box looks good and works at every width I tried. 95 of 96 tests pass. The 1 failure is expected: the live page is still the old version, because you have not said yes to an upload.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| All five page parts are there | Pass | Headline and pitch, what PCC offers (with "Help with costs"), four steps, two buttons to PCC's GED page, and three cost questions. |
| Every web link opens the right page, and the phone and email links are right | Pass. The BLS link rests on the user's check | PCC's four pages opened with the right titles. Both phone links go to 971-722-6255 and the email link goes to ged-group@pcc.edu. All match PCC's GED page, which I opened today. BLS refused my request again (error 403). You opened that link on December 26, 2026, and it has not changed. |
| At 375 pixels wide, text is readable, nothing is cut off, no sideways scrolling | Pass | I looked at pictures of the whole page at 375, 768, and 1280. Nothing is cut off or overlapping. The tests also measured 320 and 414. |
| Main colors are the four in `SPEC.md`, and text is easy to read | Pass | The box uses only Glacier White and Panther Navy. See "The new box" below. |
| One HTML file with its CSS inside it | Pass | The page loads only itself. |
| Student project note, no PCC logo, no form | Pass | The note is at the top and bottom. The only picture is the door drawing. |

**What changed on the page?** `git diff` shows only the box and its CSS. The headline, four steps, and all other words are the same.

### The new box: "Ready to start? Call PCC 971-722-6255"

**Does it make calling look like PCC's official first step?** No. It is an invitation, and it does not say "first step". "How to get started" still lists "Apply to PCC" as step 1.

| Check | Result |
|---|---|
| Phone, 375 wide | The number is 37.5px, on one line. The box is 299 x 102 pixels, which is easy to tap. |
| Tablet, 768 wide | 40px, on one line |
| Desktop, 1280 wide | 48px, on one line |
| Also measured at 320, 414, 680, and 681, and in Arial | The number is always on one line, inside its box |
| Contrast | 11.47 to 1. Normal text needs 4.5. |
| Under the mouse | Switches to white on navy, also 11.47 |
| Focus outline, for people who don't use a mouse | Navy on turquoise, 3.11. It needs at least 3, so it passes by a little. It is easy to see in the picture. |

### Fact check

| Fact | Result | Source |
|---|---|---|
| PCC's GED phone number is 971-722-6255 | Matches | https://www.pcc.edu/ged/, opened January 1, 2027 |

No other facts changed.

### "Never" rules

I found no invented facts, PCC logo, personal details, passwords, or API keys in `index.html`.

## Does the box affect finished work?

- **Flyer, posts, and video script: no problem.** Every fact they use is still on the page, and their tests pass, except for the live page check explained below. The box also helps: people who come from them now see the same "Call PCC" message.
- **The three readers' answers (Task 4): your decision.** They read the page without the box. Question 2 was "What would you do first?", and the answer guide says "apply to PCC" is correct and "contact PCC" is "Not sure yet". A new reader could now fairly answer "call PCC". See "Needs a person".
- **The live page (Task 3): needs steps after your yes.** See "Other notes".

## Tests I ran

Before I changed any tests, 90 of 92 passed. I confirmed both causes the Builder gave.

After my changes, **95 of 96 tests passed and 1 failed.**

| Test | New or old | Result |
|---|---|---|
| `tests/test_task1_facts.py` (13 tests) | Old | All passed |
| `tests/test_task2_page.py` (23 tests, for this task) | 18 old, 1 updated, 4 new | All passed |
| `tests/test_task3_online.py` (4 tests) | Old | All passed |
| `tests/test_task4_readers.py` (7 tests) | Old | All passed |
| `tests/test_task5_flyer.py` (15 tests) | Old | 14 passed. `test_web_address_opens_this_page` failed |
| `tests/test_task6_posts.py` (18 tests) | Old | All passed |
| `tests/test_task7_script.py` (16 tests) | Old | All passed |

**Why `test_web_address_opens_this_page` fails:** it compares the live page with `index.html`. The live page is exactly the last committed version, without the box. That is the only cause, so it does not count against this task. I did not change the test. It should pass after the upload.

### Test changes, all in `tests/test_task2_page.py`

Nothing was loosened.

| Test | Change | Reason |
|---|---|---|
| `test_phone_and_email_links_match_pcc` | Expects exactly two phone links and one email link, each with the right number or address. Before, it only counted two links | The box adds a phone link |
| `test_call_box_is_near_the_top_and_not_a_step` | New. Checks the exact words, number, link, and place, and that the top section never says "first step" or "step 1" | The user's decision |
| `test_steps_are_still_pccs_steps_in_order` | New. Checks the names and order of the four steps | The user's decision to keep them |
| `test_call_box_number_is_on_one_line_and_easy_to_tap` | New. Checks seven widths, in two fonts | The large number could wrap or spill out |
| `test_call_box_contrast_under_the_mouse_and_with_focus` | New | The older color test checks only the buttons |

I also updated the notes at the top of the file. I tried the tests on altered copies outside the project. They caught a "First step" label, a wrong phone link, a number too big for its box, and a weak outline.

## What to fix

Nothing.

## Needs a person

Neither of these blocks this task.

1. **Say yes or no to putting the new page online.** Until then, people who scan the flyer see the old page without the box.
2. **Decide if the three readers' answers still count.** The steps and what PCC offers have not changed, so their answers still fit most of the page. If you want to be sure, ask one or more new people after the upload. Either way, the answer guide in `reader-questions.md` should say whether "call PCC" counts as correct before you ask anyone else.

## Other notes

These did not affect the verdict.

- **After an upload, one more test will need an update.** `test_same_words_as_approved_version` in `tests/test_task3_online.py` compares the live page with the version approved in December. Its notes say to change `APPROVED_VERSION` to the new commit once you approve it.
- **Two "start" messages.** The top says "Ready to start? Call PCC", and the bottom says "Ready to take the first step?" above a button to PCC's GED page. Both are fine, but you could make them match one day.
- **Not tried on a real phone.** I checked the size and the link's number, but I did not tap it or call.
- **Callers in January.** PCC is closed through January 3, 2027, and the last intake session it lists was December 9, 2026.

## Verdict

Pass. Every Done means point is met on the new `index.html`, and no "Never" rule is broken. 95 of 96 tests pass, and the 1 failure is only because the new page is not online yet. The BLS link rests on the user's check from December 26, 2026.
