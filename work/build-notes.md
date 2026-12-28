# Build notes

_The Builder writes here after each task._

## Task 1: Check every fact on the page (try 2)

**Files changed:** `index.html`, `work/build-notes.md`

**Pay figures:** checked by the user, not by the Builder. See "Pay figures" below.

### What changed in try 2

The Tester sent try 1 back with two fixes. Both are done, and nothing else on the page changed.

1. **`index.html`, "Can I get a fee waiver?"**
   - Old: "For example, you may qualify if you receive SNAP or DHS assistance. Ask at your intake session. You need to apply again each term."
   - New: "Ask at your intake session. You need to apply again each term."
   - Why: PCC says this about its Spanish GED program. I looked again on December 26, 2026 and did not find it on PCC's main GED page, online classes page, testing page, or scholarship page. I also removed its source row and its "Unsure about" note below.
2. **"Fact sources" table below:** added the missing row for "You pay for the tests separately from your classes".

### What changed in try 1, and why

| Old wording | New wording | Why |
|---|---|---|
| Many jobs and college programs ask for a high school diploma or a GED. | Many employers, community colleges and universities accept a GED in place of a high school diploma. | PCC says a GED is accepted. I found no source for "ask for". |
| can apply for a $1,500 scholarship | can apply for a scholarship of up to $1,500 | PCC's rules say "up to $1,500 over two terms". |
| $37 to $158 (one price range only) | Kept $37 to $158, and added: "That is the range PCC lists for classes. PCC also says fees run from $60 to $190 per term, depending on your class schedule." | PCC's GED page gives both ranges. |
| Spring term applications are due March 17. | Spring term applications must be in by March 17. | Closer to PCC's words, "must be submitted by March 17". Same fact. |

No fact was removed.

### How to try it

Open `index.html` in a web browser. The try 2 change is in the second common question, "Can I get a fee waiver?". The try 1 changes are in "Why earn a GED?", "What PCC offers", step 1, and the first common question.

### Fact sources

The Builder opened and read all of these on December 26, 2026.

| Fact on the page | Source |
|---|---|
| Classes are in person or online | https://www.pcc.edu/ged/ |
| Many employers, community colleges and universities accept a GED | https://www.pcc.edu/ged/ |
| Classes cover reading, writing, math, social studies and science | https://www.pcc.edu/ged/ |
| Class fee waiver: may qualify, covered at intake, submit again each term | https://www.pcc.edu/ged/ |
| Free practice tests and free official GED tests; ask your instructor about eligibility when you start class | https://www.pcc.edu/ged/online/ (see "Unsure about") |
| Scholarship: up to $1,500, for credit classes, after finishing the GED through PCC, limited number (up to 16 a year), rules apply | https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ |
| Step 1: apply online; spring applications in by March 17 | https://www.pcc.edu/ged/ (its "Apply now" link goes to https://connect.pcc.edu/portal/app_login) |
| Step 2: CASAS reading and math tests, on campus or remote; remote needs a Windows computer | https://www.pcc.edu/ged/ and https://www.pcc.edu/testing/casas-placement-testing/ |
| Step 3: intake session, Adult Ed Navigator, class options, fee waiver | https://www.pcc.edu/ged/ |
| Step 4: navigator helps you register; pay when you register | https://www.pcc.edu/ged/ |
| Phone 971-722-6255 and email ged-group@pcc.edu | https://www.pcc.edu/ged/ |
| Classes range from $37 to $158 | https://www.pcc.edu/ged/ and https://www.pcc.edu/ged/online/ |
| Fees range from $60 to $190 per term | https://www.pcc.edu/ged/ |
| Some classes need a textbook | https://www.pcc.edu/ged/ |
| The class schedule lists the cost of each class | https://www.pcc.edu/schedule/winter/abe/ (I read the listings for ABE 0782, 0787, 0790, 0791, 0792 and 0793. Winter 2027 fees are $62.20 or $90.80 per class.) |
| GED tests cost $44 each in Oregon | https://www.ged.com/policies/oregon.html and https://www.pcc.edu/testing/high-school-equivalency/ |
| You pay for the tests separately from your classes | https://www.ged.com/policies/oregon.html (says you pay for the test online with a debit or credit card when you schedule it) and https://www.pcc.edu/ged/ (says you pay for classes when you register) |
| $176 for all four tests | Math: 4 subjects x $44. PCC's testing page says there are four subjects. |
| GED is a registered trademark of the American Council on Education | https://www.pcc.edu/ged/ |

### Pay figures (checked by the user)

The Bureau of Labor Statistics (BLS) website refused the Builder's automated request (error 403). The user was asked to compare the page with BLS in their own browser, and answered "Numbers match" on December 26, 2026. No agent has seen the BLS page.

Source: https://www.bls.gov/careeroutlook/2026/data-on-display/education-pays.htm

- $966 typical weekly pay with a high school diploma
- $770 typical weekly pay without one
- The figures are for 2025, for full-time U.S. workers age 25 and older
- "More education often goes with higher pay" was not asked about separately. The two figures above support it.

### Unsure about

- **Two price ranges.** PCC does not explain why they differ. PCC can confirm at 971-722-6255.
- **Free tests.** PCC lists these on its online classes page. Our page says "may also be available", so I kept it.
- **Intake dates.** Every session listed on PCC's GED page has passed (the last was December 9). Our page sends people there for the next dates, which PCC has not posted yet.
- **Winter break.** PCC's application page says PCC is closed December 19, 2026 through January 3, 2027. Applications sent then are processed from January 4. Our page does not mention this.
- **March 17.** PCC does not give the year. This date will go out of date after spring sign-ups.

## Task 2: Check the page's links, look, and phone layout (new try 1, after the user's decisions)

**Files changed:** `index.html` (font only), `work/build-notes.md`, and this task's status in `work/tasks.md`.

**Date checked:** December 26, 2026

### The user's answers (December 26, 2026)

The Tester answered Escalate on the first try 1, because two points needed the user. The user decided, and the tries went back to 0.

1. **Pay figures link:** the user clicked "U.S. Bureau of Labor Statistics" on the page and said it opens the BLS page with the pay numbers. The user checked this, not an agent.
2. **Google font:** the user said not to load it, and to remove it.

### What changed in `index.html`, and why

The page no longer contacts Google for its font. It uses a font already on the visitor's device.

- Removed line 9: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;700&display=swap">`
- Old: `font: 17px/1.55 Outfit, "Trebuchet MS", Arial, sans-serif;`
- New: `font: 17px/1.55 "Trebuchet MS", Arial, sans-serif;`

No words, facts, colors, or layout rules changed. I recorded every request Chrome made while loading the page, and the only one was for `index.html` itself.

### Results

| Done means point | Result | How I checked and what I saw |
|---|---|---|
| All five page parts are there | Pass | Read the page code and screenshots. Headline and pitch at the top; "What PCC offers" with "Help with costs"; four steps; "Visit PCC's GED page" button at the top and bottom; three cost questions. |
| Every link works | Pass | See "Links" below. The user checked the BLS link. I checked the others on the first try 1, and they have not changed. |
| Works at 375 pixels wide | Pass | See "Layout with the new font" below. |
| Main colors and easy-to-read text | Pass | The main colors are the four in `SPEC.md`. See "Contrast" below. The door drawing also uses a few lighter and darker shades. |
| One HTML file with its CSS inside it | Pass | All of the CSS is inside `index.html`, and nothing is loaded from another site. |
| Student project, no logo, no form | Pass | The student project note is at the top and bottom. The page has no image files, forms, input boxes, or scripts. The only picture is the door drawing. |

### Layout with the new font

I set the width inside Chrome, and the page reported the same width back each time. This computer used Trebuchet MS for all the text.

| Width | Content width | Result |
|---|---|---|
| 375 | 375 | Pass |
| 320 | 320 | Pass |
| 1280 | 1280 | Pass |

At each width, I looked at screenshots from top to bottom. Nothing was cut off or overlapping, no text or box went past the edge, and the page did not scroll sideways. The content width was the same with the `overflow-x: clip` rule turned off, so that rule is not hiding a problem. The smallest text is 15px.

Some devices, such as many Android phones, may not have Trebuchet MS. I measured all three widths again in Arial, the next font in the list, and nothing went past the edge. I did not look at the Arial screenshots.

At 375, the answer "$44 each, or $176 for all four" leaves "four" alone on a second line. The Tester saw the same thing before the font change. It is easy to read, so I left it.

### Links

On the first try 1, I opened each web link except BLS with `curl` and read the page title, not just the status code. The links have not changed, so I did not open them again.

| Link on the page | What opened |
|---|---|
| https://www.pcc.edu/ged/ (used three times) | "Adult Education & GED Test Prep at PCC" |
| https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ | "PCC GED Completer scholarship", with the scholarship rules |
| https://connect.pcc.edu/portal/app_login | "Panther Portal Login Page", where people apply for admission. PCC's GED page links to the same address. |
| https://www.pcc.edu/testing/casas-placement-testing/ | "CASAS placement testing", with drop-in times on campus |
| https://www.bls.gov/careeroutlook/2026/data-on-display/education-pays.htm | The BLS page with the pay numbers. Checked by the user, not by an agent, because BLS blocks our automated requests. |
| `tel:+19717226255` | Matches 971-722-6255 on PCC's GED page |
| `mailto:ged-group@pcc.edu` | Matches the email link on PCC's GED page |

I compared the phone and email values. I did not call or email anyone.

### Contrast

Normal text needs at least 4.5 to 1. Large text (24px, or about 18.7px if bold) needs at least 3 to 1. I measured every text and background pair again after the font change, and the numbers are the same.

| Pair | Contrast | Used for |
|---|---|---|
| White and navy, either way around | 11.47 | Top note, "What PCC offers", footer, headings, links, and buttons |
| Gray and white, either way around | 6.71 | Body text, and the $770 bar |
| White and turquoise, either way around | 3.69 | Large text only: headline, pitch (24px), $966, step numbers, the bold answers (28px), and the last heading |

Button hover is navy text on white, 11.47. I worked that out from the CSS colors and did not hover over a button.

**For later edits:** white and turquoise together only pass for large text. Do not use that pair for small text. This matters for the flyer too.

### How to try it

Open `index.html` in Chrome. To see the phone size, right-click the page, choose Inspect, click the phone and tablet icon, and set the width to 375.

### Needs a person

Nothing for this task.

### Unsure about

- I tested in Chrome on a computer, not on a real phone or in Safari. The font may look a little different on other devices.
- PCC's application page says the process is different for non-credit students. The Tester noted this in Task 1. Our link is the same one PCC's GED page uses.

## Task 3: Put the page online (try 1)

**The page is online.** Final web address, for Tasks 4 to 7:

**https://j-p08.github.io/program-marketing/**

**Files changed:** `work/build-notes.md`, and this task's status in `work/tasks.md`. `index.html` did not change.

**Date published and checked:** December 27, 2026

### The user's yes

On December 27, 2026, after being told what people would be able to see, the user said: "yes, make it public and turn on GitHub Pages". This came before either step was done.

Google Sites was not needed, because GitHub Pages worked.

### What was done

1. Checked that the GitHub project was still private, Pages was off, and GitHub's `index.html` matched the version that passed Task 2 (`aa27c1d`).
2. Made the project public:
   `gh repo edit j-p08/program-marketing --visibility public --accept-visibility-change-consequences`
3. Turned on GitHub Pages from the top of `main`:
   `gh api --method POST repos/j-p08/program-marketing/pages -f 'source[branch]=main' -f 'source[path]=/'`

Nothing was pushed, committed, installed, or deleted.

GitHub started two builds at the same moment. It cancelled one, so the status said `errored` for a short time. The other build finished, and the status is now `built`.

### Results

| Done means point | What I saw |
|---|---|
| The user said yes first | Yes. See "The user's yes" above. |
| Asked before switching to Google Sites | Not needed. |
| Opens in a private window without signing in | It opened with no sign-in using `curl` (code 200, no redirects) and in a private (incognito) Chrome session run by a command. I looked at the top part of the page there. No person has tried it by hand yet. |
| Same words as the version that passed Task 2 | The online page is identical to `aa27c1d:index.html`, character for character. |
| Final web address is written here | Yes, above. |

### How to test it

1. In Chrome, press Command + Shift + N to open a private window.
2. Go to https://j-p08.github.io/program-marketing/. It should open without asking anyone to sign in.
3. Check that the headline is "Your GED® can open the door to a better job or college." and the top note says it is a student project.
4. Open it on a phone too, if possible.

To compare the words again, run this in the project folder. No output means they match:
`curl -fsS https://j-p08.github.io/program-marketing/ | diff - <(git show aa27c1d:index.html)`

### What people can see now

The project at https://github.com/j-p08/program-marketing and all its uploaded commits are public, including old versions, `work/`, `.claude/agents/`, and `CLAUDE.md`. The `.md` files I tried (`CLAUDE.md` and `work/build-notes.md`) also open at the web address.

- **Secrets:** none found in any version of any file. The search looks for common patterns, so it can't prove there are none.
- **Personal information:** the GitHub username `j-p08` and a GitHub "noreply" address are on every commit, with dates, times, and a US Pacific time zone. No personal email address was found.
- **Contacts in the files:** only PCC's public GED phone number and email.

### For later tasks

- Every `git push` now goes public, and a changed `index.html` updates the live page. Ask the user first.
- Commit `713223a` and the current changes in `work/` are not uploaded. The page does not need them.
- **To undo:** turn Pages off with `gh api --method DELETE repos/j-p08/program-marketing/pages`, then make the project private with the command in step 2, using `private`. Ask the user first. This does not remove copies other people already made.

### Unsure about

- I did not test the live page on a real phone or in Safari.
