# Test report

- **Task:** 3. Put the page online
- **Try:** 1 out of 3
- **Date:** December 27, 2026

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| Human gate: the user said yes first | Pass | The user's yes, "yes, make it public and turn on GitHub Pages", was passed to me by the team lead, who saw the chat and said the Builder acted only after it. I did not see the time of the yes myself. GitHub shows Pages was first built on December 27 at 6:58 PM Pacific. Nothing was uploaded for this task: the last upload was on December 26. See "Other notes" for a date on GitHub that looked odd. |
| The user was asked before switching to Google Sites | Pass | Not needed. GitHub Pages worked, and the team lead says Google Sites was not used. |
| The page opens in a private browser window without signing in | Pass | It opened in a private (incognito) Chrome window with a new, empty profile, run by a command. The headline and the student project note were there. It also opened with `curl`: code 200, no redirects, no sign-in. |
| The online page shows the same words as the version that passed Task 2 | Pass | The online page is identical to `index.html` in commit `aa27c1d`, byte for byte. |
| The final web address is in `work/build-notes.md` | Pass | https://j-p08.github.io/program-marketing/ is there, and it is the same address GitHub gives for the page. |

## Tests I ran

All of these are in `tests/test_task3_online.py`. There were no older tests.

| Test | New or old | Result |
|---|---|---|
| Opens without signing in | New | Pass |
| Same words as the approved version | New | Pass |
| Opens in a private Chrome window | New | Pass |
| Address is in the build notes | New | Pass |

I also pointed the "same words" test at an older version of the page, to make sure it can fail. It did.

Checks I did by hand:

- **Newer commits:** not uploaded. GitHub's only branch, `main`, is at `0510e24`. Commit `713223a` is only on this computer.
- **Secrets:** I searched every uploaded version of every file for common password and key patterns and found none. This can't prove there are none.
- **Personal information:** I found no personal email address, phone number, or computer username in the uploaded files. Commits show the GitHub username and a GitHub "noreply" address.

## What to fix

Nothing

## Needs a person

Nothing

## Other notes

- **A date that looked odd:** GitHub's event list says the project was "made public" on December 23, before the user's yes. That time matches the project's creation to the second, and the uploads made on December 24 and 25 are missing from the public event feed. So GitHub probably reused the creation date, and the project was private until now, as the Builder said. I can't prove this.
- **Earlier uploads:** there were uploads to GitHub from December 23 to 26, before this task. I did not check whether the user said yes to each one, and I did not count them as part of this task.
- **Not tested:** a real phone or Safari.
- **Everything uploaded is public:** this includes the `work/` files and agent instructions. Two of them, `CLAUDE.md` and `work/build-notes.md`, also open at the web address.
- **For Task 4:** if the page's wording changes, the "same words" test will fail until `APPROVED_VERSION` in the test file is updated to the newly approved commit.

## Verdict

Pass. The page is online, opens without signing in, and is identical to the version that passed Task 2. Every Done means point and every test passed, and I found no broken "Never" rules.
