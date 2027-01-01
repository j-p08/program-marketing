# Test report

- **Task:** 7, Write the video script (the voice now says the phone number)
- **Try:** 1 out of 3
- **Date:** January 1, 2027

**In short:** Escalate. I found nothing for the Builder to fix, and all 92 tests pass. The only thing left is for you to time the new words.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| It takes 25 to 30 seconds to read aloud, about 65 to 80 words | **Could not check** a real person's pace. The word count passes | It has 66 words, or 75 if each digit of the phone number counts as a word. The Mac voice takes 26.4 seconds at its default speed and 29.0 at a calm pace. That is only an estimate. Your December 27 timing was for the old words. |
| It shows what is said and what is on screen for each part | Pass | All four parts have both. The read-aloud copy matches the table word for word. The part times add up to 30 seconds. |
| It ends with the first step and the web address | Pass | Both copies end with exactly the words you chose: "Ready to start? Call PCC at 971-722-6255. Or visit the web page on your screen." The number and the web address are both on screen, and the short address opens the page. |
| Every fact matches the web page | Pass | See "Fact check" below. |
| It is only a script. Nothing was filmed or edited | Pass | The file says so, and there are no video or sound files in the project. I can't see outside the project. |

### What changed since my last check

Only what your choice needed: the ending, the word count note, the reading instructions, and the "Phone number" note. The on-screen words, Parts 1 to 3, and the part times are the same.

- The reading instructions now say to read the number one digit at a time: 9-7-1, 7-2-2, 6-2-5-5.
- The notes now say the voice reads the number. Nothing still says the voice skips it.
- People who only listen now hear the number, which fixes the gap I raised last time.

### Is the timing acceptable?

Yes, for a script. I measured the Mac voice myself, with each digit spoken one at a time, and got the Builder's numbers.

| | Time in the script | Default speed | Calm pace |
|---|---|---|---|
| Part 4 | 9 seconds | 8.2 | 9.0 |
| Whole script | 30 seconds | 26.4 | 29.0 |

It is tight. At a calm pace, Part 4 uses all of its time, and the whole script has only about 1 second to spare. The other parts have no full second to give, so changing the part times would not help. Your own timing decides this.

### Fact check

I opened PCC's GED page earlier today. No facts were added since then, so I did not open it again.

| Fact in the script | Result | Source |
|---|---|---|
| A GED can open the door to a better job or college | Matches | https://www.pcc.edu/ged/ and `index.html` |
| PCC has classes to help you get ready for the GED test | Matches | https://www.pcc.edu/ged/ and `index.html` |
| Reading, writing, math, social studies and science, in person or online | Matches | https://www.pcc.edu/ged/ and `index.html` |
| You may qualify for a class fee waiver | Matches | https://www.pcc.edu/ged/ and `index.html` |
| Phone 971-722-6255, said and shown | Matches | https://www.pcc.edu/ged/ and `index.html` |

The script says to call PCC, while step 1 on the web page is "Apply to PCC". That is your decision, so I did not count it as a mismatch. The script never calls phoning a "first step", and never tells people to apply.

### "Never" rules

I found no invented facts, PCC logo, student stories, personal details, passwords, or API keys in `video-script.md`. The only phone number is PCC's public one. The student project note is on screen the whole time.

## Tests I ran

Before I changed any tests, 90 of 92 passed. The two failures were the ones the Builder reported. Both happened only because they expected "Call PCC at the number shown".

After my changes, **all 92 tests passed.**

| Test | New or old | Result |
|---|---|---|
| `tests/test_task1_facts.py` (13 tests) | Old | All passed |
| `tests/test_task2_page.py` (19 tests) | Old | All passed |
| `tests/test_task3_online.py` (4 tests) | Old | All passed |
| `tests/test_task4_readers.py` (7 tests) | Old | All passed |
| `tests/test_task5_flyer.py` (15 tests) | Old | All passed |
| `tests/test_task6_posts.py` (18 tests) | Old | All passed |
| `tests/test_task7_script.py` (16 tests, for this task) | 10 old, 5 updated today, 1 added today | All passed |

**Is the timing test fair?** Yes. The Mac voice reads "971-722-6255" one digit at a time. It took exactly as long as when I spelled out the digits, so I did not change that test.

### Test changes, all in `tests/test_task7_script.py`

None of these are committed yet, so today's earlier changes are listed too. Nothing was loosened.

| Test | Change | Reason |
|---|---|---|
| `test_ends_with_first_step_and_web_address` | **Now:** the last part must be exactly the ending you chose. **Earlier today:** the screen must show "Ready to start? Call PCC", the exact number, and the web address | The user chose calling, then chose to say the number |
| `test_facts_are_on_the_web_page` | **Now:** expects "Call PCC at 971-722-6255" in the script and on the web page. **Earlier today:** it stopped expecting "Apply to PCC" in the script, but still checks that it is the page's first step | Same decisions |
| `test_word_count` | **Now:** also checks the count with each digit as a word (75). The old count (66) is still checked | The phone number is one word on paper but ten when spoken |
| `test_each_part_fits_its_time` | **Now:** counts each digit as a word | Counting the number as one word would make this check too easy |
| `test_no_personal_information` | Earlier today: PCC's exact number is the only phone number allowed. Emails are still not allowed | The script needs PCC's public number |
| `test_does_not_say_to_apply_or_call_it_a_step` | Added earlier today. The main point and the script may not say "apply", "first step", or "step 1" | Step 1 is "Apply to PCC" on PCC's page and ours |

I also updated the notes at the top of the file. I tried the tests on altered copies outside the project. They caught a wrong number in the voice part, and the old "number shown" ending.

## What to fix

Nothing.

## Needs a person

**Please time the new words:**

1. Open `video-script.md` and find "Just the words, for reading aloud".
2. Start a timer and read it aloud at a calm, clear pace. Say "GED" and "PCC" one letter at a time, and the phone number one digit at a time.
3. Do it twice, and tell the team lead both times.

**What your time means:**

- **25 to 30 seconds:** it meets the Done means.
- **Over 30 seconds:** don't rush, because people need to catch the number. Tell the team lead, and the Builder can shorten it. One easy cut is to stop saying "Ready to start?" and only show it on screen. That saves the Mac voice a little over 1 second. I would need to check the change.
- **Under 25 seconds:** try again more slowly, mostly on the phone number.

## Other notes

These did not affect the verdict.

- **A busy last screen.** Part 4 has three things to read, plus captions and the student note. If the video is ever made, check it on a phone.
- **Mixed messages.** The video says to call, but the web page it shows says step 1 is to apply.
- **Callers in January.** PCC is closed through January 3, 2027, and the last intake session it lists was December 9, 2026.
- **The name GED®.** PCC's website says it "may not be used without permission". This is still open question 5 in `work/status.md`.

## Verdict

Escalate. Everything I could check is right, and all 92 tests pass. A person needs to time the new words, because the Mac voice is only an estimate and the ending is tight.
