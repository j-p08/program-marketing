# Test report

- **Task:** 2, Check the page's links, look, and phone layout (reopened for three design changes)
- **Try:** 1 out of 3
- **Date:** January 1, 2027

**In short:** Pass for the page on this computer. All three changes work at every width I tried. 103 of 104 tests pass. The 1 failure is there because the live page is still the old version, until you say yes to an upload.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| All five page parts are there | Pass | Headline and pitch, what PCC offers (with "Help with costs"), four steps, two buttons to PCC's GED page, and three cost questions. |
| Every web link opens the right page, and the phone and email links are right | Pass. The BLS link rests on the user's check | PCC's four pages opened with the right titles. All three phone links go to 971-722-6255 and both email links go to ged-group@pcc.edu. BLS refused my request again (error 403). The user opened that link on December 26, 2026, and it has not changed. |
| At 375 pixels wide, text is readable, nothing is cut off, no sideways scrolling | Pass | I looked at a picture of the whole page and measured it, also in Arial. |
| Main colors are the four in `SPEC.md`, and text is easy to read | Pass | The new parts use only those colors. The new white text on turquoise is large enough for its contrast (about 3.7 to 1; large text needs 3). |
| One HTML file with its CSS inside it | Pass | The page loads only itself. |
| Student project note, no PCC logo, no form | Pass | The note is at the top and bottom. The only picture is the door drawing. |

### The three design changes

| Change | Result | What I saw |
|---|---|---|
| 1. Path through the steps | Pass | A turquoise line joins circles 1 to 4 and stops at 4. It touches no text. It runs sideways at 901 pixels and wider, and down the left side at 900 and narrower. Measured at 320, 375, 768, 900, 901, and 1280, in two fonts. |
| 2. "See the four steps" link, and the deadline | Pass | The link is under the top button, is 47 pixels tall, and jumps to "How to get started". The March 17 sentence is bold navy on its own line. |
| 3. Larger phone and email | Pass | Both are 24px (they were 17px) and appear again under the last button. Each link is 48 pixels tall and stays on one line. |

### Did anything else change?

No other words or looks changed. I read every difference from `v1.0`. I also compared sizes, fonts, and colors of 69 parts of the two versions at 375, 768, and 1280, including "What PCC offers" and the "Call PCC" box. I found no differences.

One layout change comes with the path: from 521 to 900 pixels wide, the steps are now in one column instead of two.

### Fact check

| Fact | Result | Source |
|---|---|---|
| Phone 971-722-6255 and email ged-group@pcc.edu | Matches | https://www.pcc.edu/ged/, opened January 1, 2027 |
| Spring term applications must be in by March 17 | Matches ("must be submitted by March 17") | Same page |

No other facts changed. I found no invented facts, PCC logo, personal details, passwords, or API keys in `index.html`.

## Tests I ran

Before I changed any tests, 93 of 96 passed. After my changes, **103 of 104 passed and 1 failed.**

| Test | New or old | Result |
|---|---|---|
| `tests/test_task1_facts.py` (13 tests) | Old | All passed |
| `tests/test_task2_page.py` (31 tests, for this task) | 20 old, 3 updated, 8 new | All passed |
| `tests/test_task3_online.py` (4 tests) | Old | All passed |
| `tests/test_task4_readers.py` (7 tests) | Old | All passed |
| `tests/test_task5_flyer.py` (15 tests) | Old | 14 passed. `test_web_address_opens_this_page` failed |
| `tests/test_task6_posts.py` (18 tests) | Old | All passed |
| `tests/test_task7_script.py` (16 tests) | Old | All passed |

**Why that test fails:** it compares the live page with `index.html`. I compared them myself: the live page is exactly the same file as `v1.0`. I did not change the test. It should pass after an upload.

### Test changes, all in `tests/test_task2_page.py`

Nothing was loosened.

- **Updated, `test_every_web_link_is_one_we_check`:** links inside the page are now checked by a new test, which allows only `#steps` and requires that place to exist.
- **Updated, `test_phone_and_email_links_match_pcc`:** expects the exact new list of five links, in order.
- **Updated, `test_other_widths`:** also checks 521, 680, 681, 900, and 901.
- **New, 8 tests:** the in-page link, the jump link's place, the contact details after the last button, the path, link size, the jump itself, the deadline, and the focus outlines.

I tried the tests on 11 altered copies of the page outside the project, such as a broken path and a wrong phone number. They caught all 11.

## What to fix

Nothing.

## Needs a person

Nothing blocks this task. After you approve it, putting the new page online still needs your separate yes.

## Other notes

These did not affect the verdict.

- **The path is turquoise, not white.** `work/status.md` says "white path", but white would not show on the white background behind the steps.
- **After an upload,** set `APPROVED_VERSION` in `tests/test_task3_online.py` to the new approved version, or `test_same_words_as_approved_version` will fail.
- **README pictures:** the two web page screenshots in `docs/images/` were made before these changes.
- **Not tried on a real phone.** I measured the page in Chrome, and did not call or email anyone.

## Verdict

Pass. Every Done means point and all three design changes are met, and no "Never" rule is broken. My rules ask for every test to pass, and 1 of 104 does not. I still chose Pass because that test checks the live page, not this task's work, and only an upload you approve can clear it. The same failure was handled this way earlier on January 1, 2027.
