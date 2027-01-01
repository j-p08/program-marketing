# Test report

- **Task:** 6, Write three social media posts (new round)
- **Try:** 2 out of 3
- **Date:** January 1, 2027

**In short:** Pass. The LinkedIn post no longer calls phoning PCC the "First step". Every Done means point is met, and all 87 tests passed.

## The fix from try 1

| What I asked for | What I saw |
|---|---|
| Drop the "First step" label in the LinkedIn post, and keep the call and the number | Fixed. It now opens: "Interested in GED® classes at Portland Community College (PCC)? Call PCC at 971-722-6255 and ask how to get started." This reads as an invitation, not as PCC's official step. |
| Update that post's main point, length, and note | Fixed. The main point is "Call PCC to ask how to get started." The length is 458 characters, which is right. The note says not to label calling as the first step. |

The Facebook and Instagram posts have the same words I checked in try 1. Only the image note under the Instagram post changed, and it matches what I found.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| Exactly three posts, each with its own main point | Pass | Facebook: a GED can help, and PCC can help you get ready. Instagram: lowering the cost. LinkedIn: call PCC to ask how to get started. |
| Each post has a platform, a date, and the web address | Pass | Tuesday, January 5; Thursday, January 7; Tuesday, January 12, 2027. The weekdays are right. The full address is in each post once. The page opens and is identical to `index.html`. |
| Each post fits its platform's length limit | Pass | Facebook 477, Instagram 603, LinkedIn 458 characters. The limits are 2,200 for Instagram and 3,000 for LinkedIn. I have no source from Meta for Facebook's 63,206, but the post is also far under the 2,200 our test uses. |
| Every fact matches the web page | Pass | See "Fact check" below. |
| No student stories, real or made up | Pass | I read all three. There are none. |
| Human gate: nothing was posted without a yes from the user | Pass, based on records | `posts.md`, `work/status.md`, and the build notes say nothing was posted. The team lead says no agent posted anything and the user has not reported posting. All three dates are in the future, and I found no sign of posting in the command log. I can't see any social media account. |

### Fact check

I opened PCC's pages earlier today, for try 1. The fix added no new facts, so I did not open them again.

| Fact in the posts | Result | Source |
|---|---|---|
| A GED can open the door to a better job or college; many employers, community colleges and universities accept it in place of a diploma | Matches | https://www.pcc.edu/ged/ |
| Classes cover reading, writing, math, social studies and science, in person or online | Matches | https://www.pcc.edu/ged/ |
| You may qualify for a class fee waiver; ask at the intake session | Matches | https://www.pcc.edu/ged/ |
| Free practice tests and free official GED tests may also be available | Matches. PCC lists these for online classes and says to ask about eligibility | https://www.pcc.edu/ged/online/ |
| Scholarship of up to $1,500 toward credit classes, limited number, eligibility rules apply | Matches: "up to $1,500 over two terms", up to 16 each academic year | https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ |
| Phone 971-722-6255 | Matches | https://www.pcc.edu/ged/ |
| Getting started includes an intake session; students meet their Adult Ed Navigator, learn about class options, and can ask about a waiver | Matches | https://www.pcc.edu/ged/ |

The posts say to call PCC, while step 1 on the web page is "Apply to PCC". That is your decision from today, so I did not count it as a mismatch.

### "Never" rules

I found no invented facts, PCC logo, personal details, passwords, or API keys in `posts.md` or the draft image. The only phone number is PCC's public one.

## Tests I ran

**All 87 tests passed.** I did not change any tests in try 2.

| Test | New or old | Result |
|---|---|---|
| `tests/test_task1_facts.py` (13 tests) | Old | All passed |
| `tests/test_task2_page.py` (19 tests) | Old | All passed |
| `tests/test_task3_online.py` (4 tests) | Old | All passed |
| `tests/test_task4_readers.py` (7 tests) | Old | All passed |
| `tests/test_task5_flyer.py` (13 tests) | Old | All passed |
| `tests/test_task6_posts.py` (16 tests, for this task) | 9 old, 4 updated and 3 new in try 1 | All passed |
| `tests/test_task7_script.py` (15 tests) | Old | All passed |

### Test changes from try 1, all in `tests/test_task6_posts.py`

These are not committed yet, so they are listed again here.

| Test | Change | Reason |
|---|---|---|
| `test_facts_are_on_the_web_page` | Replaced "Apply to PCC online" with "Call PCC at 971-722-6255" for all three posts. Added the intake session for LinkedIn | The user chose calling instead of applying |
| `test_steps_are_in_the_same_order_as_the_page` | Still checks the page's four steps. LinkedIn no longer has to list all four, but any steps a post mentions must be in the page's order | The steps were removed because of the user's decision |
| `test_no_personal_information` | PCC's number, written exactly as 971-722-6255, is the only phone number allowed. It also catches more ways of writing a number. Emails are still not allowed | The posts now need PCC's public number |
| `test_every_number_is_on_the_web_page` | Ignores the period that ends a sentence, and checks the phone number as one whole number | It was reading "6255." with the period |
| `test_each_post_says_to_call_pcc` | New. Each post must say "call PCC at 971-722-6255" exactly once | Checks the user's decision |
| `test_no_post_says_to_apply_to_pcc` | New. "Apply" is allowed only in the scholarship sentences | Checks the user's decision |
| `test_calling_is_not_labeled_as_a_step` | New. No post may say "first step" or "step 1" | Step 1 is "Apply to PCC" on PCC's page and ours |

## What to fix

Nothing.

## Needs a person

Nothing to check. The task still needs the user's approval before it is marked done and committed. Posting needs a separate yes.

## Other notes

These did not affect the verdict.

**The draft image, `design/instagram-post-2.png`** (checked in try 1, and not changed since):

- **Wording:** "There may be help with the cost of a GED®." matches the web page and the Instagram post.
- **Label and logo:** it says "Student class project. Not an official PCC post." and has no PCC logo.
- **Web address:** the short address on it opens the page.
- **Readability:** the headline is large and clear, and nothing is cut off. The web address and student note are small for a phone. I looked at the full-size image, not at a real phone.
- **No phone number:** it shows only the web address. The caption has the number. Using the image is your choice.

**Before posting:**

- **Mixed messages.** The posts say to call, but the web page, flyer, and video script still say to apply first. You have already decided to change the flyer.
- **No new intake sessions.** The last one PCC lists was December 9, 2026. The posts give no dates, so they are still correct, but callers may have to wait. Check PCC's GED page again on the day you post.
- **PCC is closed through January 3, 2027.** That is before the first post. I did not call the number or find its hours.
- **The name GED®.** PCC's website says it "may not be used without permission". This is still open question 5 in `work/status.md`.

## Verdict

Pass. The one problem from try 1 is fixed, every Done means point is met, all 87 tests pass, and I found no broken "Never" rule. That nothing was posted rests on the project's records and the team lead's word.
