# Test report

- **Task:** 4, Ask three people to read the page (new round)
- **Try:** 1 out of 3
- **Date:** December 29, 2026

**In short:** Pass. The message is ready, no reader details were found, and all 84 tests passed. Two points rest on your word, because only you can know them.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| `reader-questions.md` has a short message with the web address and the two questions | Pass | I read it. It has the right address and exactly the two questions, and it doesn't give the answers away. The address opens (code 200, no sign-in). |
| Human gate: the user contacted the readers. No agent contacted anyone | Pass, on your word | The team lead says you confirmed on December 27, 2026 that you contacted all three yourself. I can't check this. I found nothing in the project that says otherwise. |
| The user reports that three people read the page and answered both questions correctly | Pass, on your word and decision | The team lead says you reported this on December 27, 2026, and said on December 28 that the answers count for this round. The results table agrees. See "Reader 1" below. |
| No reader's name or personal details are saved | Pass | See "Private information" below. |
| If a reader was confused, one round of wording fixes, with a yes before uploading | Pass, not needed | The results table says "Nothing reported" for all three readers. The page did not change. |

### Reader 1

Reader 1 said PCC lets you complete a GED, but did not mention classes or getting ready for the test. By the written guide alone, that is a "No". You knew this and chose to count it as correct, so I followed your decision.

For Readers 2 and 3, the file records only "Yes" for each question, not their words. I could not compare their answers with the guide.

### Is it the same page they read?

Yes, as far as the saved versions show. `index.html` is identical, byte for byte, in the version that passed Task 2 (`aa27c1d`), the version saved with the answers (`ab38e49`), GitHub's `main`, today's file, and the live page.

### Private information

- **Results table:** I read it. It uses only Reader 1, 2, and 3.
- **Other files:** I searched the `.md` and `.html` files for lines about readers, and read those lines. I found no names or personal details.
- **Project history:** I searched every saved version for emails, phone numbers, common password and key patterns, and lines about Reader 1, 2, or 3. The only contact details were PCC's public phone and email, and Anthropic's "noreply" address in commit messages.
- **Limit:** a search can't recognize every name.

### Fact check

I opened PCC's pages today and compared them with the answer guide in `reader-questions.md`.

| Fact in the answer guide | Result | Source |
|---|---|---|
| PCC has classes that help people get ready for the GED test, in person or online | Matches | https://www.pcc.edu/ged/ |
| There may be help with costs | Matches ("may qualify for a class fee waiver") | https://www.pcc.edu/ged/ |
| There is a scholarship people can apply for after finishing a GED through PCC | Matches | https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ |
| Applying to PCC is step 1, before the placement tests, intake session, and paying | Matches | https://www.pcc.edu/ged/ |

## Tests I ran

I ran all 84 tests: **84 passed and 0 failed.** No test was added, changed, skipped, or removed. The Task 4 tests already cover what code can check for this task.

| Test | New or old | Result |
|---|---|---|
| `tests/test_task1_facts.py` (13 tests) | Old | All passed |
| `tests/test_task2_page.py` (19 tests) | Old | All passed |
| `tests/test_task3_online.py` (4 tests) | Old | All passed |
| `tests/test_task4_readers.py` (7 tests, for this task) | Old | All passed |
| `tests/test_task5_flyer.py` (13 tests) | Old | All passed |
| `tests/test_task6_posts.py` (13 tests) | Old | All passed |
| `tests/test_task7_script.py` (15 tests) | Old | All passed |

## What to fix

Nothing.

## Needs a person

Nothing to check. The task still needs your approval before it is marked done and committed.

## Other notes

These did not affect the verdict.

- **Reader 1's answer is public.** `reader-questions.md` opens at the web address, as the Builder's notes say. It has no name, but it does describe the answer. The answer guide is public too, so any new readers could find it.
- **The page may not make the classes clear enough.** One of three readers did not mention them. It may just have been a short answer.
- **Two "first steps" on the page:** I agree with the Builder's note. The last button says "Ready to take the first step?" and opens PCC's GED page, but step 1 is "Apply to PCC".
- **The fact-check skill is not committed.** The latest commit tells the Builder and Tester to use it, but `.claude/skills/` is not saved in git yet.
- **An old note in `work/status.md`:** it still says "The project is finished. All seven tasks are done", but Tasks 4 to 7 are open again.

## Verdict

Pass. Every Done means point is met, all 84 tests pass, and I found no broken "Never" rule. Who contacted the readers, and what they answered, rest on the user's word.
