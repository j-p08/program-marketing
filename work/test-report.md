# Test report

- **Task:** 6, Write three social media posts
- **Try:** 1 out of 3
- **Date:** December 27, 2026

**In short:** the three posts are ready to use as drafts. Nothing needs fixing.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| Exactly three posts, each with its own main point | Pass | Facebook: a GED can help, and PCC can help you get ready. Instagram: ways to lower the cost. LinkedIn: the first step, Apply to PCC. |
| Each has a platform, a date, and the web address | Pass | Facebook is Tuesday, January 5, 2027. Instagram is Thursday, January 7. LinkedIn is Tuesday, January 12. These match the user's choices, and the weekdays are right. Each post has the full address once. The address opens the live page, which is identical to `index.html`. |
| Each fits its platform's length limit | Pass | My own count, with spaces, line breaks, and the link: Facebook 457, Instagram 534, LinkedIn 480. LinkedIn's help page says 3,000, and Meta's developer page says 2,200 for Instagram. For Facebook's 63,206, I found only news and marketing sites, not a page from Meta. |
| Every fact matches the web page | Pass | I compared every fact with `index.html`. The limiting words are all kept: "may qualify", "may also be available", "up to $1,500", "a limited number", and "eligibility rules apply". The four steps are in the right order. I also opened PCC's GED, online classes, and scholarship pages today, and they agree. |
| No student stories, real or made up | Pass | I read all three posts. None describes a person or has a quote. |
| Human gate: nothing was posted without a yes | Pass | The user said "Only write them, post nothing". The team lead says no agent was given access to a social media account, and the Builder reports posting nothing. The Builder's setup file gives it no browser tool. I did not open any social media account to look. |

I also checked that each post says "Student class project, not an official PCC post" as its second paragraph, and that no post says "we" or "our" as if PCC wrote it. There are no passwords, API keys, or personal information in `posts.md`.

## Tests I ran

All 30 tests passed.

| Test | New or old | Result |
|---|---|---|
| `tests/test_task6_posts.py`: number of posts, dates, link, length, facts, limiting words, step order, student note, wording, personal information (13 tests) | New | Pass |
| `tests/test_task5_flyer.py`: the flyer (13 tests) | Old | Pass |
| `tests/test_task3_online.py`: the page is online and unchanged (4 tests) | Old | Pass |

To check the new tests, I made 11 mistakes on purpose in a temporary copy of the posts, such as removing "up to". The tests caught all 11.

## What to fix

Nothing

## Needs a person

Nothing for this task. Posting still needs the user's yes.

## Other notes

- **Intake sessions:** two posts mention the intake session. Today PCC's GED page lists no session after December 9, 2026. Before posting in January, check that PCC has added new dates.
- **Fact check before posting:** the posts go out after the December 2026 check, so look at PCC's page again on the day.
- **Instagram:** it needs an image, and none has been made. Links in captions can't be tapped, so the web address may need to go in the profile. `posts.md` says both.
- **Not previewed:** I did not see how the posts look inside any app.
- **Project finish date:** the posting dates are after the January 3, 2027 finish date. The task only asks for posts that are ready to use.
- **Prices:** class prices are left off on purpose, because that question is still open.
- **GED name:** whether it is okay to use GED® is still an open question in `work/status.md`. It applies to the posts too.

## Verdict

Pass. Every Done means point is met, all 30 tests pass, and I found no broken "Never" rule.
