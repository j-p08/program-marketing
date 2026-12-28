# Test report

- **Task:** 7, Write the video script
- **Try:** 1 out of 3
- **Date:** December 27, 2026

**In short:** I found nothing to fix. One thing needs a person: read the script aloud once with a timer.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| It takes 25 to 30 seconds to read aloud, about 65 to 80 words | Fail: Could not check fully | The word count passes: 70 words. The time is not settled, because computer voices gave 24.4 to 31.3 seconds. See "Timing" below. |
| It shows what is said and what is on screen for each part | Pass | All four parts have both. The part times (4, 14, 3 and 9 seconds) follow on with no gaps and add up to 30. The copy for reading aloud has the same words as the table. |
| It ends with the first step and the web address | Pass | In the last part, the voice says "Your first step: Apply to PCC" and points to the address on the screen. Both are shown for all 9 seconds. The task does not say the address must be spoken. Typed as shown, it opens the live page. |
| Every fact matches the web page | Pass | I compared each fact with `index.html`. "You may qualify" is kept for the fee waiver, and no prices are given. PCC's GED page today also supports the class subjects, in person or online, the fee waiver, and applying first. |
| It is only a script. Nothing was filmed or edited. | Pass | The project has no video or sound files. The script is not on the live site. The Builder reports filming and uploading nothing. I can't see outside this project. |

### Timing

I had the Mac read the words into a temporary file, without playing it aloud.

| Voice | Seconds | In 25 to 30? |
|---|---|---|
| Samantha (the default), normal speed | 24.4 | No, 0.6 short |
| Samantha, slower (150 setting) | 26.9 | Yes |
| Reed, normal speed | 28.2 | Yes |
| Shelley, normal speed | 28.2 | Yes |
| Fred, normal speed | 30.0 | Yes, just |
| Kathy, normal speed | 31.3 | No, 1.3 over |

The Builder's two times are correct. A calm reader will probably fit, but these voices disagree, so they can't prove it.

### "Never" rules

- The student project note is on screen the whole time.
- The script tells the video maker not to use PCC's logo or student stories, and it contains neither.
- I found no personal information, passwords, or keys in the script.

## Tests I ran

All 52 tests passed.

| Test | New or old | Result |
|---|---|---|
| `tests/test_task7_script.py`: words, times, ending, address, facts, note, privacy (15 tests) | New | Pass |
| `tests/test_task3_online.py`: the page is online and unchanged (4 tests) | Old | Pass |
| `tests/test_task4_readers.py`: the reader message and results (7 tests) | Old | Pass |
| `tests/test_task5_flyer.py`: the flyer (13 tests) | Old | Pass |
| `tests/test_task6_posts.py`: the posts (13 tests) | Old | Pass |

- The new timing test uses the slower voice, so its pass does not settle the timing point.
- I made 10 mistakes on purpose in a temporary copy, such as a wrong address. The new tests caught all 10.

## What to fix

Nothing

## Needs a person

Read "Just the words" in `video-script.md` aloud once, at a calm pace, with a phone timer.

- **If it takes 25 to 30 seconds:** tell the team lead the time. That settles the only open point.
- **If it is shorter or longer:** tell the team lead the time, so the Builder can add or cut a few words.

## Other notes

- **Listening without looking:** someone who only hears the video won't get the address. Put the full link in the video's description, as the script's notes suggest.
- **Typing the address:** it only works with a small "p" and "m" in `program-marketing`. With capitals there, the page is not found.
- **Not drawn yet:** nobody can check how the screens look on a phone until someone makes them.
- **GED® name:** open question 5 in `work/status.md` also applies to a video.

## Verdict

Escalate. Every other point passes, but only a person can confirm that reading it aloud takes 25 to 30 seconds. The computer voices gave times both inside and outside that range.
