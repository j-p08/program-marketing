# Test report

- **Task:** 1, Check every fact on the page (new round)
- **Try:** 1 out of 3, tested again after the user's decisions
- **Date:** December 28, 2026

**In short:** The missing fact is now in the build notes, and I found nothing wrong on the page. This pass depends on two decisions you made today: your own check of the pay figures counts, and the 5 test failures caused by the offline page are accepted.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| Every PCC fact matches PCC's website | Pass | I opened PCC's pages again today and compared them with the whole page. Everything matches. See "PCC facts" below. |
| Every other fact matches a trusted source | Pass, based partly on your check | **Pay figures:** no agent has seen the BLS page. It refused my request again today (error 403). This part rests only on your December 26 check, which you decided counts. **Test price:** I checked this myself. GED.com and PCC both say $44 per test, there are four tests, and 4 x $44 = $176. |
| `work/build-notes.md` lists each fact with its source link and the date it was checked | Pass | The missing row is there, and its sources support it. Every fact now has a source and a date. |
| Any fact without a source is removed from the page | Pass | I found a source for every fact except the BLS pay figures, which rest on your check. Nothing needs to be removed. |

### What the Builder changed

- **New row, "The CASAS reading and math tests show which classes fit you":** correct. PCC's page for ABE 0787 recommends a CASAS reading score of 221 or higher and a math score of 217 or higher. Its page for ABE 0792 requires a CASAS reading score of 235 or higher.
- **New sentence under "Pay figures":** correct. It matches your decision in `work/status.md`.
- **`index.html`:** not changed. It is the same as the version saved when Task 2 was finished.

### PCC facts

| Fact on the page | Where PCC says it |
|---|---|
| $37 to $158, and $60 to $190 per term | GED page |
| Some classes need a textbook; the schedule lists class costs | GED page. The two class pages I opened show fees of $90.80 and $62.20 |
| Fee waiver: may qualify, ask at intake, apply each term | GED page |
| Free practice and official tests may be available; ask your instructor | Online classes page |
| Scholarship of up to $1,500 for credit classes, limited number, rules apply | Scholarship page: up to $1,500 over two terms, up to 16 a year |
| Apply online; spring applications in by March 17 | GED page |
| CASAS reading and math tests, on campus or remote; remote needs Windows | GED page and CASAS page |
| Intake session, navigator, class options, pay when you register | GED page |
| 971-722-6255 and ged-group@pcc.edu | GED page. The links use the same number and address |
| Subjects, in person or online, who accepts a GED, trademark | GED page |

### "Never" rules

I found none broken: no made-up facts, PCC logo, private personal information, passwords, or API keys.

## Tests I ran

I ran all 65 tests: **60 passed and 5 failed.** No test was changed, skipped, or removed.

| Test | New or old | Result |
|---|---|---|
| `tests/test_task1_facts.py` (13 tests) | New this round | All passed, including the one that failed last time |
| `tests/test_task3_online.py` (4 tests) | Old | 1 passed, 3 failed |
| `tests/test_task4_readers.py` (7 tests) | Old | All passed |
| `tests/test_task5_flyer.py` (13 tests) | Old | 12 passed, 1 failed |
| `tests/test_task6_posts.py` (13 tests) | Old | All passed |
| `tests/test_task7_script.py` (15 tests) | Old | 14 passed, 1 failed |

### The 5 failures you accepted

These are still failures. They are the same 5 named in `work/status.md`, and there are no others.

| Test | What it got |
|---|---|
| Task 3: `test_opens_without_signing_in` | 404 instead of 200 |
| Task 3: `test_opens_in_private_chrome_window` | GitHub's "Site not found, 404" page |
| Task 3: `test_same_words_as_approved_version` | The words of that 404 page instead of ours |
| Task 5: `test_web_address_opens_this_page` | Error 404 |
| Task 7: `test_shown_address_opens_the_page` | 404 instead of 200 |

**Is the 404 the only cause?** Yes, as far as I can tell. I ran the same 5 tests against a temporary copy of `index.html` served only on this computer, and all 5 passed. The test files were not changed. Another GitHub Pages address opened normally, so the internet connection was not the problem.

## What to fix

Nothing.

## Needs a person

Nothing to fix or decide for the test. As always, the task still needs your yes before it is marked done or committed.

## Other notes

These did not affect the verdict.

- **The offline page affects later tasks.** You accepted the 5 failures for Task 1 only. The same 5 will fail in every later task while the page is offline. Task 3 can't pass offline, because its Done means says the page opens. Open question 6 in `work/status.md` covers this.
- **Application page.** The Panther Portal tells people in "Community Education/non-credit" courses not to apply there, and PCC calls Adult Education a non-credit program. PCC's GED page still sends students to it, so our link is right. PCC can confirm at 971-722-6255.
- **Two price ranges.** The large text shows only the lower one, $37 to $158. Whether to keep both is still an open question in `work/status.md`.
- **Scholarship.** It is only for people who finished their GED within the last year. The page links to the rules but does not say this.
- **Dates.** The last intake session PCC lists was December 9. PCC is closed through January 3, and applications sent before then are processed starting January 4. The March 17 date will go out of date after spring sign-ups.

## Verdict

Pass. Every Done means point is met, with the pay figures resting on your own check. My rules normally need every test to pass, so this pass depends on you accepting the 5 offline failures for Task 1. I found no other failures.
