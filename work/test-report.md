# Test report

- **Task:** 6, Write three social media posts (reopened for the new Instagram opening and image)
- **Try:** 1 out of 3
- **Date:** January 1, 2027

**In short:** Pass. Your new Instagram opening holds up, the image uses the flyer's open door, and all 91 tests passed.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| Exactly three posts, each with its own main point | Pass | Facebook: a GED can help, and PCC can help you get ready. Instagram: there may be help with the cost, for people without a diploma. LinkedIn: call PCC to ask how to get started. See "The openings are close" in "Other notes". |
| Each post has a platform, a date, and the web address | Pass | Tuesday, January 5; Thursday, January 7; Tuesday, January 12, 2027. The weekdays are right. The full address is in each post once. The live page opens and is identical to `index.html`. |
| Each post fits its platform's length limit | Pass | Facebook 477, Instagram 675, LinkedIn 458 characters. The limits are 2,200 for Instagram and 3,000 for LinkedIn. I have no source from Meta for Facebook's 63,206, but the post is also far under the 2,200 our test uses. |
| Every fact matches the web page | Pass | See "The new opening" below. The other facts have not changed since I checked them against PCC's pages earlier today. |
| No student stories, real or made up | Pass | I read all three. There are none. |
| Human gate: nothing was posted without a yes from the user | Pass, based on records | `posts.md`, `work/status.md`, and the build notes say nothing was posted. All three dates are in the future, and I found no sign of posting in the command log. I can't see any social media account. |

**Posts 1 and 3:** `git diff` shows no change since the last commit.

### The new opening

"No high school diploma? A GED® can open the doors of opportunity to higher paying jobs and access to more education. PCC can help you."

| Claim | Result | Why |
|---|---|---|
| Can open doors to higher paying jobs | **Matches in meaning.** Stronger words than the page, but supported | The web page says a GED can open the door to "a better job", that many employers accept it in place of a diploma, and that "More education often goes with higher pay", with $966 and $770 a week. GED's official website, https://www.ged.com/, says grads "can earn on average $9,000 more a year" and have "gone on to college and better jobs". |
| Can open doors to more education | Matches | PCC says many community colleges and universities accept it: https://www.pcc.edu/ged/ |
| PCC can help you | Matches | The page says PCC can help you get ready for the test. |

**Does the wording need to change? No.** The word "can" makes it a possibility, not a promise, so keep that word. Two limits to know about:

- The GED website sells the test, so it is not a neutral source. I did not find how it worked out the $9,000, so don't add that number to a post.
- The page's pay figures compare people with and without a high school diploma. They are not about GED holders. The BLS website refused my request again (error 403), so the figures rest on your check from December 26, 2026.

If you ever want words closer to the page, "a better job" could replace "higher paying jobs". This is optional.

### The image, `design/instagram-post-2.png`

I looked at it at full size and at 390 pixels wide, about the width of a phone.

| Check | Result |
|---|---|
| Same drawing as the flyer | Yes, by eye: the open door, mountain, sun, path, and floor light, with the same shades |
| Size | 1080 x 1350 |
| Headline | "No high school diploma? A GED® can open doors." It fits the caption. |
| Web address | "j-p08.github.io/program-marketing" is right, and it opens the page |
| Student note | "Student class project. Not an official PCC post." |
| Colors | Turquoise `#008EAA`, navy `#003865`, and white `#FAFAFA` from `SPEC.md`. The other shades come from the flyer's drawing. |
| Contrast | All the words are white on navy, 11.47 to 1. Normal text needs 4.5. |
| Readable at phone width | Yes, including both small lines. They were too small in the December 30 draft. |
| Cut off or overlapping | Nothing |
| PCC logo | None |

`design/design-philosophy.md` and the image note in `posts.md` both describe this image correctly.

### "Never" rules

I found no invented facts, PCC logo, personal details, passwords, or API keys in `posts.md` or the image. The only phone number is PCC's public one.

## Tests I ran

All 89 tests passed before I changed anything. With my two new tests, **all 91 passed.**

| Test | New or old | Result |
|---|---|---|
| `tests/test_task1_facts.py` (13 tests) | Old | All passed |
| `tests/test_task2_page.py` (19 tests) | Old | All passed |
| `tests/test_task3_online.py` (4 tests) | Old | All passed |
| `tests/test_task4_readers.py` (7 tests) | Old | All passed |
| `tests/test_task5_flyer.py` (15 tests) | Old. Its changes from earlier today are not committed yet | All passed |
| `tests/test_task6_posts.py` (18 tests, for this task) | 15 old, 1 updated, 2 new | All passed |
| `tests/test_task7_script.py` (15 tests) | Old | All passed |

### Test changes, all in `tests/test_task6_posts.py`

Nothing was loosened.

| Test | Change | Reason |
|---|---|---|
| `test_instagram_opening_is_the_one_the_user_chose` | New. The opening must be your exact words, including "can" | Checks the user's decision. I tried "will" in a copy, and the test caught it |
| `test_instagram_image_is_there_and_the_right_size` | New. The image must exist, be 1080 x 1350, and hold no username or folder path | The image is now part of the post |
| `test_facts_are_on_the_web_page` | Added "higher paying jobs" and "access to more education", each matched to its support on the web page | The opening has new claims |

I also updated the notes at the top of the file.

## What to fix

Nothing.

## Needs a person

Nothing to check. The task still needs the user's approval before it is marked done and committed. Posting needs a separate yes.

## Other notes

These did not affect the verdict.

- **The openings are close.** Facebook starts "A GED® can open the door to a better job or college", and Instagram now says nearly the same thing. The rest of the Instagram post is still about cost, but people may have to tap "more" to see it, and the image does not mention cost. This comes from the wording you chose, so it is up to you.
- **Small note to update.** `posts.md` says the Tester has not checked the new image. That is now out of date.
- **The old image is still online.** The public GitHub project shows the December 30 draft until the next upload.
- **Mixed messages.** The posts say to call, but the web page and video script still say to apply first.
- **Before posting.** PCC lists no intake session after December 9, 2026, so callers may have to wait. Check PCC's GED page again that day.
- **The name GED®.** PCC's website says it "may not be used without permission". This is still open question 5 in `work/status.md`.

## Verdict

Pass. Every Done means point is met, the new opening is supported by the web page and GED's official website, the image is right, and all 91 tests pass. That nothing was posted rests on the project's records.
