# Test report

- **Task:** 4, Ask three people to read the page
- **Try:** 1 out of 3
- **Date:** December 27, 2026

**In short:** the message is good and nothing needs fixing. One point needs a short answer from the user: did you contact the readers yourself?

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| `reader-questions.md` has a short message with the web address and the two questions | Pass | The message has the right address once, and both questions word for word. The address opens the live page. The message does not mention the GED, classes, or applying, so it does not give the answers away. The answer guide comes after it, marked "DO NOT SEND". |
| Human gate: the user contacted the readers. No agent contacted anyone. | Fail: Could not check | The user reported readers' answers, which suggests they contacted them. But the team lead says the user did not say so outright, and no file records it. The team lead says no agent was asked to contact anyone, and the agents report contacting no one. I can't check either part myself. |
| The user reports that three people read the page and answered both questions correctly | Pass, on the user's word and decision | See "The readers' answers" below. By the written guide alone, Reader 1's first answer would not count. |
| No reader's name or personal details are saved | Pass | I read the results and looked through the project's text files. Readers appear only as Reader 1, 2, and 3. The only phone number and email that belong to anyone are PCC's public ones. |
| If a reader was confused, the page got one round of wording fixes, with a yes before upload | Pass, not needed | No reader was reported as confused. `index.html` has not changed since Task 2, and the live page has the same words. |

### The readers' answers

No agent saw the readers' replies. This is all the user's word, passed to me by the team lead.

| Reader | Question 1 | Question 2 |
|---|---|---|
| Reader 1 | The user gave the answer: PCC lets you complete a GED, as an equal to a diploma. **This does not meet the written guide**, which says "No" if they don't mention getting ready for the GED. The user was told this and chose to count it as correct. | Meets the guide: apply to PCC, then take the placement tests. |
| Readers 2 and 3 | The user reported only "Yes", not the readers' words, so I can't compare them with the guide. | Same: only "Yes". |

I passed this point because the Done means asks for the user's report. It does not say who decides what is correct, and the user made the choice knowing about the gap. The results table records that decision openly.

## Tests I ran

All 37 tests passed.

| Test | New or old | Result |
|---|---|---|
| `tests/test_task4_readers.py`: message, address, questions, no answers given away, results table, emails and phone numbers (7 tests) | New | Pass |
| `tests/test_task3_online.py`: the page is online and unchanged (4 tests) | Old | Pass |
| `tests/test_task5_flyer.py`: the flyer (13 tests) | Old | Pass |
| `tests/test_task6_posts.py`: the posts (13 tests) | Old | Pass |

To check the new tests, I made 9 mistakes on purpose in a temporary copy, such as a wrong address. The tests caught all 9. The tests can't prove who sent the message or what the readers said.

## What to fix

Nothing

## Needs a person

The user needs to answer one question: **Did you contact all three readers yourself?**

- **If yes:** the team lead can write that in `work/status.md`. It settles the only open point, and nothing needs to be rebuilt.
- **If no:** tell the team lead who contacted them, without names.

## Other notes

- **What Reader 1's answer may show:** one reader of three did not say that PCC has classes to get ready for the test. They may have just given a short answer, or the page may not make it clear enough. No change is needed for this task.
- **Readers 2 and 3:** the results table does not say that only "Yes" was reported. A short note would make the record clearer.
- **Out of date:** in `work/status.md`, open question 2 (finding three readers) looks answered. Question 4 (visiting PCC's GED page first) did not come up in Reader 1's answer.

## Verdict

Escalate. The human gate needs the user to confirm that they contacted the readers, because no agent can check that. Every other point passes, with Reader 1's first answer counted by the user's decision, not by the written guide.
