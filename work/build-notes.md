# Build notes

_The Builder writes here after each task._

**Current task: Task 2, reopened (January 1, 2027).** Go to the "Task 2" section below. The user approved Tasks 5, 6, and 7. The other sections are kept because they may be needed again: fact sources (Task 1), the final web address (Task 3), and how to rebuild the flyer (Task 5).

## Task 1: Check every fact on the page (new round, try 1)

**Files changed:** `work/build-notes.md` (this section), and this task's status in `work/tasks.md`. `index.html` did not change.

**Result:** on December 28, 2026, I opened every source again except BLS. Every PCC and GED test fact on the page still matches, so no wording changed.

**Not checked today:** the pay figures. BLS refused the automated request again (error 403). They rest on the user's own check on December 26, 2026. See "Pay figures" below.

### Earlier round (December 26, 2026): what changed in try 2

The Tester sent try 1 back with two fixes. Both are done, and nothing else on the page changed.

1. **`index.html`, "Can I get a fee waiver?"**
   - Old: "For example, you may qualify if you receive SNAP or DHS assistance. Ask at your intake session. You need to apply again each term."
   - New: "Ask at your intake session. You need to apply again each term."
   - Why: PCC says this about its Spanish GED program. I looked again on December 26, 2026 and did not find it on PCC's main GED page, online classes page, testing page, or scholarship page. I also removed its source row and its "Unsure about" note below.
2. **"Fact sources" table below:** added the missing row for "You pay for the tests separately from your classes".

### Earlier round (December 26, 2026): what changed in try 1, and why

| Old wording | New wording | Why |
|---|---|---|
| Many jobs and college programs ask for a high school diploma or a GED. | Many employers, community colleges and universities accept a GED in place of a high school diploma. | PCC says a GED is accepted. I found no source for "ask for". |
| can apply for a $1,500 scholarship | can apply for a scholarship of up to $1,500 | PCC's rules say "up to $1,500 over two terms". |
| $37 to $158 (one price range only) | Kept $37 to $158, and added: "That is the range PCC lists for classes. PCC also says fees run from $60 to $190 per term, depending on your class schedule." | PCC's GED page gives both ranges. |
| Spring term applications are due March 17. | Spring term applications must be in by March 17. | Closer to PCC's words, "must be submitted by March 17". Same fact. |

No fact was removed.

### How to try it

Open `index.html` in a web browser and compare it with the sources below. Nothing changed in this round. From the earlier round, the try 2 change is in the second common question, "Can I get a fee waiver?". The try 1 changes are in "Why earn a GED?", "What PCC offers", step 1, and the first common question.

### Fact sources

The Builder opened and read all of these on December 28, 2026. The last row is the exception.

| Fact on the page | Source | Date checked |
|---|---|---|
| Classes are in person or online | https://www.pcc.edu/ged/ | December 28, 2026 |
| Many employers, community colleges and universities accept a GED in place of a diploma | https://www.pcc.edu/ged/ | December 28, 2026 |
| Classes cover reading, writing, math, social studies and science | https://www.pcc.edu/ged/ | December 28, 2026 |
| Class fee waiver: may qualify, covered at intake, submit again each term | https://www.pcc.edu/ged/ | December 28, 2026 |
| Free practice tests and free official GED tests; ask your instructor about eligibility when you start class | https://www.pcc.edu/ged/online/ (see "Unsure about") | December 28, 2026 |
| Scholarship: up to $1,500, for credit classes, after finishing the GED through PCC, limited number (up to 16 a year), rules apply | https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ | December 28, 2026 |
| Step 1: apply online; spring applications in by March 17 | https://www.pcc.edu/ged/ (its "Apply now" link goes to https://connect.pcc.edu/portal/app_login) | December 28, 2026 |
| Step 2: CASAS reading and math tests, on campus or remote; remote needs a Windows computer | https://www.pcc.edu/ged/ and https://www.pcc.edu/testing/casas-placement-testing/ | December 28, 2026 |
| Step 2: The CASAS reading and math tests show which classes fit you | https://www.pcc.edu/schedule/winter/abe/abe0787/ (recommends CASAS reading and math scores) and https://www.pcc.edu/schedule/winter/abe/abe0792/ (requires a CASAS reading score) | December 28, 2026 |
| Step 3: intake session, Adult Ed Navigator, class options, fee waiver | https://www.pcc.edu/ged/ | December 28, 2026 |
| Step 4: navigator helps you register; pay when you register | https://www.pcc.edu/ged/ | December 28, 2026 |
| Phone 971-722-6255 and email ged-group@pcc.edu | https://www.pcc.edu/ged/ | December 28, 2026 |
| Classes range from $37 to $158 | https://www.pcc.edu/ged/ and https://www.pcc.edu/ged/online/ | December 28, 2026 |
| Fees range from $60 to $190 per term, depending on class schedule | https://www.pcc.edu/ged/ | December 28, 2026 |
| Some classes need a textbook, which you buy | https://www.pcc.edu/ged/ | December 28, 2026 |
| The class schedule lists the cost of each class | https://www.pcc.edu/schedule/winter/abe/ (I read the listings for ABE 0782, 0787, 0790, 0791, 0792 and 0793. Winter 2027 fees are $62.20 or $90.80 per class.) | December 28, 2026 |
| GED tests cost $44 each in Oregon | https://www.ged.com/policies/oregon.html and https://www.pcc.edu/testing/high-school-equivalency/ | December 28, 2026 |
| You pay for the tests separately from your classes | https://www.ged.com/policies/oregon.html (pay online with a debit or credit card when you schedule the test) and https://www.pcc.edu/ged/ (pay for classes when you register) | December 28, 2026 |
| $176 for all four tests | Math: 4 subjects x $44. https://www.pcc.edu/testing/high-school-equivalency/ says there are four subjects. | December 28, 2026 |
| GED is a registered trademark of the American Council on Education | https://www.pcc.edu/ged/ | December 28, 2026 |
| Pay figures: $966, $770, and who they cover | https://www.bls.gov/careeroutlook/2026/data-on-display/education-pays.htm | December 26, 2026, by the user |

### Pay figures (checked by the user)

The Bureau of Labor Statistics (BLS) website refused the Builder's automated request (error 403). The user was asked to compare the page with BLS in their own browser, and answered "Numbers match" on December 26, 2026. No agent has seen the BLS page. On December 28, 2026 BLS refused the Builder again (error 403), so this was not checked again. The user decided on December 28, 2026 that their December 26 check counts for this round.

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
- **Which application.** PCC's GED page links "Apply now" to the Panther Portal, and so do we. But the portal page tells people in "Community Education/non-credit" courses not to apply there, and PCC's GED page calls Adult Education "a non-credit program". I followed the GED page. PCC can confirm at 971-722-6255.
- **In person or online.** PCC's Winter 2027 schedule lists social studies (ABE 0792) and science (ABE 0793) online only. Math, reading and writing are listed both ways. The page is still correct, because PCC says classes are held in person and online, but not every subject is offered both ways each term.

## Task 2: Three design changes (reopened a second time, January 1, 2027, try 1)

**Files changed:** `index.html`, `work/build-notes.md`, and this task's status in `work/tasks.md`.

**Result:** the three changes the user chose are on the page on this computer. The live page is still the approved version, and stays that way until the user says yes to an upload.

### What changed in `index.html`, and why

1. **The path.** An 8-pixel turquoise line now links the step circles, like the path in the drawing. It stops at step 4. It runs sideways on wide screens and down the left side at 900 pixels or less. The two-column layout for tablets is gone, because the path would have had to jump between rows.
2. **Finding the first step.** A "See the four steps" link sits under the top button and jumps to the steps. It is 20px bold, underlined, white, and 47 pixels tall. The March 17 sentence now has its own line in bold navy. Its words did not change.
3. **Contact details.** The "Questions?" line is now 24px (it was 17px). The last section has a new sentence: "Want to talk to someone first? Call PCC at 971-722-6255 or email ged-group@pcc.edu." Each phone and email link in these two sentences is 48 pixels tall.

Not changed: all other words, the "Call PCC" box, fonts, "What PCC offers", the drawing, and the four colors.

### Results

- I measured 320, 375, 521, 768, 900, 901, and 1280 pixels wide. There is no sideways scrolling, each line starts and ends at a circle, no line touches text, and no phone number or email is split across lines.
- I looked at pictures of the whole page at 320, 375, 768, 901, and 1280.
- The new link jumps to the steps heading and leaves 40 pixels of space above it. The new links show a focus outline.
- White on turquoise is about 3.7 to 1, which is enough only for large text. All the new white text is large: 20px bold or 24px.

### Tests that now fail (for the Tester)

93 of 96 tests passed. I did not edit any tests.

| Test | Why it fails | Kind |
|---|---|---|
| `test_every_web_link_is_one_we_check` in `tests/test_task2_page.py` | It counts `#steps`, the new link inside the page, as an unknown web link. | The test needs updating |
| `test_phone_and_email_links_match_pcc` in `tests/test_task2_page.py` | It expects 3 phone and email links. There are now 5. It stops before it checks PCC's website, so I checked that myself (below). | The test needs updating |
| `test_web_address_opens_this_page` in `tests/test_task5_flyer.py` | The live page is not the new version yet. | Expected until an upload |

### Fact sources

No facts changed. I opened PCC's page again to confirm the three that were moved or repeated.

| Fact | Source | Date checked |
|---|---|---|
| Phone 971-722-6255 and email ged-group@pcc.edu | https://www.pcc.edu/ged/ | January 1, 2027 |
| Spring term applications must be in by March 17 | https://www.pcc.edu/ged/ ("must be submitted by March 17") | January 1, 2027 |

### How to try it

Open `index.html` in Chrome. Click "See the four steps", then make the window narrower to see the path turn from sideways to downward.

### Unsure about

- I did not try it on a real phone, and did not call or email anyone.
- The three readers saw the page before these changes.

## Task 2, earlier round: the "Call PCC" box (January 1, 2027, approved by the user)

**Files changed:** `index.html`, `work/build-notes.md`, and this task's status in `work/tasks.md`.

**Date:** January 1, 2027

**Result:** the top of the page now has a "Call PCC" box. This is only on this computer. **The live page is still the old version until the user says yes to an upload.**

### The user's decision (January 1, 2027, passed on by the team lead)

The flyer, posts, and video script now say to call PCC. The user agreed to add a clear "Call PCC" message near the top of the page, and to keep PCC's four steps exactly as they are, because they match PCC's website.

### What changed in `index.html`

- **New words:** "Ready to start? Call PCC" and "971-722-6255". They are in the top turquoise section, after the intro sentence and above the "Visit PCC's GED page" button.
- **How it works:** the whole box is one link, `tel:+19717226255`, so it is easy to tap. On a 375-pixel phone it is 299 pixels wide and 103 tall.
- **Look:** a Glacier White box with Panther Navy words. The number is much larger than the button's words, so calling stands out. The button did not change.
- **CSS:** one new group of rules, `.call`, and one line in the phone section for the number's size.
- **Not changed:** the headline, intro sentence, four steps, "Questions?" line, cost questions, last section, and footer. The box does not say "first step".

### Results (January 1, 2027)

| Width | Number | What I saw |
|---|---|---|
| 375 (phone) | 37.5px, one line | The box and button are stacked under the intro, and the drawing is below them. |
| 768 (tablet) | 40px, one line | The words are on the left and the drawing is on the right, sitting on the bottom edge. |
| 1280 (desktop) | 48px, one line | Same as the tablet, with more space. |

- I looked at pictures of the whole page at these three widths. Nothing is cut off or overlapping.
- I also measured 13 widths from 320 to 1280. There is no sideways scrolling, and the number stays on one line inside its box, in Trebuchet MS and in Arial.
- I fixed one problem along the way: my first version of the number was wider than its box on tablets.
- **Contrast:** navy on white is 11.47, and it swaps to white on navy under the mouse. The keyboard focus outline is navy on turquoise, 3.11 (it needs at least 3). No white words were added on turquoise.
- It is still one HTML file with its CSS inside, and has no script, form, or PCC logo.
- **Links:** the tests opened every web link except BLS, which refused my request again today (error 403). That link rests on the user's check on December 26, 2026.

### Tests that now fail (for the Tester)

90 of 92 tests passed. I did not edit any tests.

| Test | Why it fails | Kind |
|---|---|---|
| `test_phone_and_email_links_match_pcc` in `tests/test_task2_page.py` | It expects 2 phone and email links. The page now has 3, because of the new box. | The test needs updating for the user's decision |
| `test_web_address_opens_this_page` in `tests/test_task5_flyer.py` | It compares the live page with `index.html`. The new version is not online yet. | Expected until the user says yes to an upload |

I found no real problem with the page behind either one.

### Fact source (January 1, 2027)

| Fact added to the page | Source | Date checked |
|---|---|---|
| PCC's GED phone number is 971-722-6255 | https://www.pcc.edu/ged/ ("Get help") | January 1, 2027 |

### How to try it (January 1, 2027)

Open `index.html` in Chrome. To see the phone size, right-click the page, choose Inspect, click the phone and tablet icon, and set the width to 375. Clicking the box on a computer may offer to start a call. You can cancel it.

### Unsure about (January 1, 2027)

- **Not tried on a real phone.** I did not tap the link or call the number.
- **The three readers.** They read the page on December 27, 2026, before this box was added. I know of no one outside the team who has read the new version.
- **Notes in Tasks 5, 6, and 7** say the web page tells people to apply first. With this change, the page says both: call at the top, and apply as step 1.
- **Callers in January.** PCC is closed through January 3, 2027, and lists no new intake sessions (see Task 6).
- **Safety hook.** It blocked my first try at saving these notes, most likely because of the word "keyboard". The user then said yes to saving them with the Edit tool.

## Task 2, earlier round (December 28, 2026)

**Files changed:** `work/build-notes.md` (this section), and this task's status in `work/tasks.md`. `index.html` did not change.

**Date checked:** December 28, 2026

**Result:** the page meets every Done means point. One link, BLS, rests on the user's own check on December 26, 2026, because BLS refused my request again (error 403).

### The user's answers (December 26, 2026)

The Tester answered Escalate on the first try 1 of the earlier round, because two points needed the user.

1. **Pay figures link:** the user clicked "U.S. Bureau of Labor Statistics" on the page and said it opens the BLS page with the pay numbers. The user checked this, not an agent.
2. **Google font:** the user said not to load it, and to remove it.

### Earlier round (December 26, 2026): what changed in `index.html`, and why

The page no longer contacts Google for its font. It uses a font already on the visitor's device.

- Removed line 9: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;700&display=swap">`
- Old: `font: 17px/1.55 Outfit, "Trebuchet MS", Arial, sans-serif;`
- New: `font: 17px/1.55 "Trebuchet MS", Arial, sans-serif;`

### Results (December 28, 2026)

| Done means point | Result | How I checked and what I saw |
|---|---|---|
| All five page parts are there | Pass | Read the page code and pictures of the whole page. Headline and pitch at the top; "What PCC offers" with "Help with costs"; four steps; "Visit PCC's GED page" button at the top and bottom; three cost questions. |
| Every link works | Pass, with BLS checked by the user | See "Links" below. |
| Works at 375 pixels wide | Pass | See "Layout" below. |
| Main colors and easy-to-read text | Pass | The main colors are the four in `SPEC.md`. See "Contrast" below. The door drawing also uses a few lighter and darker shades. |
| One HTML file with its CSS inside it | Pass | There is one style block inside `index.html`. Chrome's only request while loading the page was for `index.html` itself. |
| Student project, no logo, no form | Pass | The student project note is at the top and bottom. The page has no image files, forms, input boxes, or scripts. The only picture is the door drawing. |

### Layout

I opened the local file in Chrome without a window, set the width, and measured the page.

| Width | Content width | Sideways scrolling | Text or boxes past the edge | Text overlapping |
|---|---|---|---|---|
| 375 | 375 | None | None | None |
| 320, 414, 520, 681, 901 and 1280 | Same as the width | None | None | None |

- I also tried to scroll sideways at each width, and the page did not move.
- The results were the same with the `overflow-x: clip` rule turned off, so that rule is not hiding a problem.
- The results were the same in Arial, the next font in the list. Some devices, such as many Android phones, may not have Trebuchet MS.
- The smallest text is 15px.
- I looked at pictures of the whole page, top to bottom, at 375 and 1280. Nothing was cut off or overlapping. The other widths and Arial were measured only.

At 375, the answer "$44 each, or $176 for all four" leaves "four" alone on a second line. It is easy to read, so I left it.

### Links

I opened each web link with `curl` and read the page title, not just the status code.

| Link on the page | What opened on December 28, 2026 |
|---|---|
| https://www.pcc.edu/ged/ (used three times) | Opened (200): "Adult Education & GED Test Prep at PCC" |
| https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ | Opened (200): "PCC GED Completer scholarship", with the scholarship rules |
| https://connect.pcc.edu/portal/app_login | Opened (200): "Panther Portal Login Page", where people apply for admission. PCC's GED page links to the same address. |
| https://www.pcc.edu/testing/casas-placement-testing/ | Opened (200): "CASAS placement testing", with drop-in times |
| https://www.bls.gov/careeroutlook/2026/data-on-display/education-pays.htm | Refused my request (403, "Access Denied"). I did not try to get around it. The user opened it on December 26, 2026 and said it is the right page. |
| `tel:+19717226255` | Matches 971-722-6255 on PCC's GED page |
| `mailto:ged-group@pcc.edu` | Matches the email link on PCC's GED page |

I compared the phone and email values. I did not call or email anyone.

### Contrast

Normal text needs at least 4.5 to 1. Large text (24px, or about 18.7px if bold) needs at least 3 to 1. I measured the text and background colors in Chrome at 375 and 1280, and every pair passes.

| Pair | Contrast | Used for |
|---|---|---|
| White and navy, either way around | 11.47 | Top note, "What PCC offers", footer, headings, links, and buttons |
| Gray and white, either way around | 6.71 | Body text, and the $770 bar |
| White and turquoise, either way around | 3.69 | Large text only: headline, pitch (24px), $966, step numbers, the bold answers (28px), and the last heading |

When the mouse is over a button, it changes to navy text on white, 11.47. I turned on that state in Chrome to check it.

**For later edits:** white and turquoise together only pass for large text. Do not use that pair for small text. This matters for the flyer too.

### How to try it

Open `index.html` in Chrome. To see the phone size, right-click the page, choose Inspect, click the phone and tablet icon, and set the width to 375.

### Unsure about

- I tested in Chrome on a computer, not on a real phone or in Safari. The font may look a little different on other devices.
- PCC's application page says the process is different for non-credit students. The Tester noted this in Task 1. Our link is the same one PCC's GED page uses.

## Task 3: Put the page online (new round, try 1)

**The page is online.** Final web address, for Tasks 4 to 7:

**https://j-p08.github.io/program-marketing/**

**Files changed:** `work/build-notes.md` (this section), and this task's status in `work/tasks.md`. `index.html` did not change.

**Date published again and checked:** December 28, 2026

### The user's yes

- **December 28, 2026 (this round):** the team lead told the user what would become public: the web page, the 12 files already on GitHub, and the history of the 21 commits already there. The user answered: "Yes, go online". This came before anything was made public again.
- **December 27, 2026 (first time):** after being told what people would be able to see, the user said: "yes, make it public and turn on GitHub Pages". This came before either step was done.

Google Sites was not needed either time, because GitHub Pages worked.

### What was done

**December 27, 2026:** the project was made public and Pages was turned on. Later that day, after the project was finished, the user asked to make it private again. That took the page offline (error 404).

**December 28, 2026:** after the user's yes, the team lead did these steps. The Builder did not repeat them.

1. Checked that GitHub's `main` branch was the reviewed version.
2. Made the project public:
   `gh repo edit j-p08/program-marketing --visibility public --accept-visibility-change-consequences`
3. Turned on GitHub Pages from the top of `main`:
   `gh api --method POST repos/j-p08/program-marketing/pages -f 'source[branch]=main' -f 'source[path]=/'`

Nothing was uploaded (pushed). The team lead saw the status say `errored` at first, and the address gave a 404 for about a minute. Then the page opened and the status said `built`. GitHub's list shows two builds started one second apart: one was cancelled and the other succeeded. The same thing happened on December 27.

### Results (checked by the Builder, December 28, 2026)

| Done means point | What I saw |
|---|---|
| The user said yes first | Yes, as reported by the team lead and recorded in `work/status.md`. See "The user's yes" above. |
| Asked before switching to Google Sites | Not needed. |
| Opens in a private window without signing in | It opened with no sign-in using `curl` (code 200, no redirects) and in a private (incognito) Chrome session with a new, empty profile, run by a command. I looked at a picture of the top part of the page. I have no record of a person trying a private window by hand. |
| Same words as the version that passed Task 2 | The online page is identical to `index.html`, byte for byte. That file has not changed since `aa27c1d`, and it is the version that passed Task 2 again today. |
| Final web address is written here | Yes, above. |

The 4 tests in `tests/test_task3_online.py` passed.

### How to test it

1. In Chrome, press Command + Shift + N to open a private window.
2. Go to https://j-p08.github.io/program-marketing/. It should open without asking anyone to sign in.
3. Check that the headline is "Your GED® can open the door to a better job or college." and the top note says it is a student project.
4. Open it on a phone too, if possible.

To compare the words again, run this in the project folder. No output means they match:
`curl -fsS https://j-p08.github.io/program-marketing/ | diff - <(git show aa27c1d:index.html)`

### What people can see now

The project at https://github.com/j-p08/program-marketing is public. GitHub's newest commit is `0510e24` (December 26, 2026). People can see:

- **12 files:** `index.html`, `CLAUDE.md`, `SPEC.md`, `TEAM.md`, `.gitignore`, the three files in `.claude/agents/`, and the four files in `work/`. These are the December 26 versions. The `.md` files I tried (`SPEC.md` and `work/status.md`) also open at the web address.
- **21 commits:** all their messages and older versions of those files.

**Not on GitHub:** the 14 newer commits on this computer, from `713223a` to `a3218ca`. They include the flyer, posts, video script, reader questions, and tests. GitHub gave a 404 for `a3218ca`, and `flyer.pdf` and `posts.md` give a 404 at the web address.

What I found when I searched every public file and commit:

- **Secrets:** none found. The search looks for common patterns, so it can't prove there are none.
- **Personal information:** the GitHub username `j-p08` and a GitHub "noreply" address are on every commit, with dates, times, and a US Pacific time zone. No personal email address was found.
- **Contacts in the files:** only PCC's public GED phone number and email.

### For later tasks

- Every `git push` now goes public, and a changed `index.html` updates the live page. Ask the user first. On December 28, 2026 the user said not yet to uploading the newer commits. The page does not need them.
- If the project is made private again, the page, the flyer's QR code, and the links in the posts and script stop working.
- **To undo:** turn Pages off with `gh api --method DELETE repos/j-p08/program-marketing/pages`, then make the project private with the command in step 2, using `private`. Ask the user first. This does not remove copies other people already made.

### Unsure about

- I did not test the live page on a real phone or in Safari. The user's phone scan of the flyer on December 27, 2026 did open it, before it went offline.

## Task 4: Ask three people to read the page (new round, try 1)

**Files changed:** `work/build-notes.md` (this section), and this task's status in `work/tasks.md`. `reader-questions.md` and `index.html` did not change.

**Date:** December 29, 2026

**Result:** `reader-questions.md` already meets the Done means, so I left it alone. No agent contacted anyone.

### The user's decisions

- **December 27, 2026:** the user confirmed that they contacted all three readers themselves, and reported that all three answered both questions correctly. They chose to count Reader 1's first answer as correct, even though it did not mention classes or test prep.
- **December 28, 2026:** the user said those answers count for this round.

### Results

| Done means point | What I saw |
|---|---|
| Message with the web address and two questions | Yes. The message has the right address and exactly the two questions. The address opens (code 200). |
| The user contacted the readers | Yes, on the user's word. I can't check this. |
| Three people answered both questions correctly | Yes, on the user's word and their decision about Reader 1. By the written guide alone, Reader 1's first answer would be a "No". |
| No names or personal details saved | None found. I read `reader-questions.md`, and searched the project's text files for emails and phone numbers. Only PCC's public ones came up. I also searched the project's history for lines about Reader 1, 2, or 3, and found no names. |
| If a reader was confused, one round of wording fixes | Not needed. No confusion was reported. |

**The page is the same one the readers read.** `index.html` is identical in the approved version (`aa27c1d`, December 26), the version saved when the answers were recorded (`ab38e49`, December 27), GitHub's `main`, and today's file. The live page matches it too.

### How to try it

1. Open `reader-questions.md` and read the message and the results table.
2. In the project folder, run `python3 -B -m unittest tests/test_task4_readers.py`.
3. To see that the page has not changed, run `git diff aa27c1d -- index.html`. No output means no changes.

### Fact sources

No new facts were added. The message has no PCC facts to check except PCC's full name. The answer guide's facts match `index.html`, and I opened PCC's pages again today.

| Fact in the answer guide | Source | Date checked |
|---|---|---|
| Classes help you get ready for the GED test, in person or online | https://www.pcc.edu/ged/ | December 29, 2026 |
| There may be help with costs (a class fee waiver) | https://www.pcc.edu/ged/ | December 29, 2026 |
| Scholarship to apply for after finishing a GED through PCC | https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ | December 29, 2026 |
| Applying to PCC is step 1. Placement tests, the intake session, and paying come later | https://www.pcc.edu/ged/ | December 29, 2026 |

### Unsure about

- **Reader answers are public now.** The December 28 upload put `reader-questions.md` on GitHub, and it opens at the web address. It has no names, but it does describe Reader 1's answer. The Task 3 list of what is public was written before that upload.
- **The answer guide is public too.** Use a new check if you ever ask more readers, because they could find the answers.
- **Two "first steps" on the page.** The last part says "Ready to take the first step?" above a button to PCC's GED page, but step 1 is "Apply to PCC". No reader was reported as confused by this, so nothing was changed.

## Task 5: Make the flyer (reopened January 1, 2027, try 1)

**Files changed:** `flyer.html`, `flyer.pdf` (rebuilt), `work/build-notes.md`, and this task's status in `work/tasks.md`. `index.html`, the posts, the video script, and the tests did not change.

**Date:** January 1, 2027

**Result:** the flyer has a new headline that matches the Instagram post, and it tells people to call PCC at 971-722-6255 instead of applying.

### The user's decisions (January 1, 2027, passed on by the team lead)

1. Refer people to call PCC rather than apply.
2. Change the big headline to match the new Instagram message.

The user has seen a draft with both changes. `flyer.html` is identical to it.

The Done means asks for "the first step". Here that is the user's chosen action, calling PCC. The flyer avoids the words "First step", because PCC's GED page and `index.html` list applying as step 1.

### What changed

The headline at the top and the box at the bottom:

| Part | Old | New |
|---|---|---|
| Headline | "Your GED® can open the door to a better job or college." | "No high school diploma? A GED® can open doors." |
| Box heading | "First step: Apply to PCC" | "Ready to start? Call PCC" |
| Phone number | Only in the small note at the bottom | Also in the box at 24pt, as a link that starts a call when tapped in the PDF |
| Text | "Scan the code with your phone camera. It opens a student-made web page with the link to PCC's online application and all four steps to get started." | "Ask how to get started with GED classes." and "To learn more, scan the code with your phone camera. It opens a student-made web page." |

Two small CSS changes style the phone number: its color (navy) and its size. The QR code, the door drawing, the web address, and all other words are the same. The scholarship line still says "apply", because it is about the scholarship.

**Canvas-design skill:** I did not use it. This is a small text change to a finished design.

### Results (January 1, 2027)

| Done means point | What I saw |
|---|---|
| User said yes before any install | Nothing was installed. |
| One letter-size page, readable | 1 page, 8.5 x 11 inches. The headline fits on three lines: "No high school / diploma? A GED® can / open doors." I looked at a picture of the whole page: nothing is cut off or overlapping. All text is at least half an inch from every edge. The smallest text is still 12pt. |
| Headline, offer, first step, web address | All there. The first step is calling PCC, as explained above. |
| QR code opens the page | The QR drawing did not change. The computer's QR reader read the right address from the new PDF, in color and in black and white. The live page opens and is identical to `index.html`. **Not scanned with a phone since the rebuild.** |
| Facts and colors match | Facts match the web page (table below). All four `SPEC.md` colors are in the PDF. |
| Student project, no PCC logo | The note is at the bottom. The only pictures are the door drawing and the QR code. |

I found no username or folder path in the PDF. `index.html` still opens in Chrome.

### Tests that now fail (for the Tester)

89 of 91 tests passed. These 2, both in `tests/test_task5_flyer.py`, fail because of the new headline. I did not edit any tests. The Tester had already updated this file for the change to calling.

| Test | The one check that fails | Why |
|---|---|---|
| `test_headline_offer_first_step_and_address` | "Your GED® can open the door to a better job or college." | The flyer's headline is now "No high school diploma? A GED® can open doors." |
| `test_facts_are_on_both_flyer_and_web_page` | The same old headline | It must be on both the flyer and the web page. It is now only on the web page. The new headline is not on the web page word for word, so swapping it into this list would fail too. |

### Earlier round (December 27, 2026): files made

`flyer.pdf` (the one to print) and `flyer.html` (the editable source).

### What was made on December 27, 2026, and why

A one-page flyer with the web page's headline and door drawing, "What PCC offers", "First step: Apply to PCC" (changed on January 1, 2027), a QR code, and the web address. The student project note is at the bottom.

- Class prices are left off, because the two price ranges are still an open question.
- The March 17 date is left off, because it would make a printed flyer go out of date.
- The paper is left white to save ink. Glacier White `#FAFAFA` is used for the words on turquoise. The other main colors are turquoise, navy, and gray from `SPEC.md`. The door drawing has the same extra shades as on the web page, and the QR code is black on white so it scans well.

### Tools used

Nothing was installed. I used Google Chrome to make the PDF, and the Mac's built-in tools (through `swift`) to make and read the QR code. No online QR service was used.

### How to rebuild the PDF

After editing `flyer.html`, run this in the project folder:

`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --user-data-dir="$(mktemp -d)" --no-pdf-header-footer --print-to-pdf="$PWD/flyer.pdf" "file://$PWD/flyer.html"`

The QR code is a drawing inside `flyer.html`. It only needs to change if the web address changes.

### Results (December 27, 2026)

| Done means point | What I saw |
|---|---|
| User said yes before any install | Not needed. Nothing was installed. |
| One letter-size page, readable when printed | 1 page, 8.5 x 11 inches, with 0.5 inch margins. The smallest text is 12pt (the bottom note), and body text is 13pt. I looked at pictures of the PDF in color and in black and white. |
| Headline, offer, first step, web address | All there. |
| QR code opens the page | A QR reader on this computer read the code from pictures of the finished PDF, in color and in black and white. It gave exactly https://j-p08.github.io/program-marketing/. The live page matches `index.html`. The user then scanned it with a phone on December 27, 2026, and it opened the page. |
| Facts and colors match | See the table below. |
| Student project, no PCC logo | The note is at the bottom. The only pictures are the door drawing and the QR code. |

The black part of the QR code is about 1.7 inches wide, with an empty border 4 squares wide on every side.

Contrast uses the numbers in Task 2: white on turquoise is 3.69, so it is used only for the 31pt headline and 18pt pitch. All smaller text is navy or gray on white.

The PDF's hidden details hold a title, the date and time, and the Chrome version. I found no name or folder path.

### Fact sources

I opened every source below on January 1, 2027. Every fact also matches `index.html`, though the headline uses different words. The scholarship wording is slightly shorter on the flyer, with the same meaning. The advice to call is the user's choice. PCC lists the number under "Get help", not as a step.

| Fact on the flyer | Source | Date checked |
|---|---|---|
| Headline: without a high school diploma, a GED can open doors. On the web page: "can open the door to a better job or college" and "If you left school without a diploma, a GED gives you another way forward" | https://www.pcc.edu/ged/ (accepted in place of a diploma by many employers, community colleges and universities) | January 1, 2027 |
| PCC helps you get ready for the test; classes in person or online | https://www.pcc.edu/ged/ | January 1, 2027 |
| Classes cover reading, writing, math, social studies and science | https://www.pcc.edu/ged/ | January 1, 2027 |
| You may qualify for a class fee waiver | https://www.pcc.edu/ged/ | January 1, 2027 |
| Free practice tests and free official GED tests may be available | https://www.pcc.edu/ged/online/ (listed for online classes; ask the instructor about eligibility) | January 1, 2027 |
| Scholarship of up to $1,500 toward PCC credit classes after finishing the GED through PCC; limited number each year; eligibility rules apply | https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ (up to 16 each academic year) | January 1, 2027 |
| The code opens a student-made web page | https://j-p08.github.io/program-marketing/ | January 1, 2027 |
| Phone 971-722-6255 | https://www.pcc.edu/ged/ | January 1, 2027 |
| GED is a registered trademark of the American Council on Education | https://www.pcc.edu/ged/ | January 1, 2027 |

### How to try it

1. Open `flyer.pdf`.
2. Point a phone camera at the QR code. It should open https://j-p08.github.io/program-marketing/.
3. Print one copy at 100% (Actual size). Check that nothing is cut off, then scan the code on the paper.

### Unsure about

- **Phone and paper.** No agent can scan with a real phone or print on paper. The user's checks on December 27, 2026 were of the old version. The user needs to scan and print the new one, or decide that the old checks still count.
- **Mixed messages.** The flyer says to call, but the web page it opens says step 1 is to apply. The flyer and the web page also have different headlines now.
- **"Details were checked in December 2026."** This note is still on the flyer. The facts were checked again on January 1, 2027, but I left the note alone because it was not part of the change.
- **The name GED®.** PCC's website says it "may not be used without permission". This is still an open question in `work/status.md`. Ask the teacher before handing out many copies.
- **Callers in January.** PCC is closed through January 3, 2027, and lists no new intake sessions (see Task 6). I did not call the number or look up its hours.
- **After printing.** Paper cannot be updated. If the web address stops working or a fact changes, old copies will be wrong.

## Task 6: Write three social media posts (reopened January 1, 2027, try 1)

**Files changed:** `posts.md` (Post 2 only), `design/instagram-post-2.png` (replaced), `design/design-philosophy.md` (rewritten to fit the new image), `work/build-notes.md`, and this task's status in `work/tasks.md`.

**Date:** January 1, 2027

**Result:** the Instagram post has the user's new opening line and a new image to match. I posted nothing and contacted no one.

### The Instagram change (reopened, try 1)

The user asked for a new opening, approved the wording below, and agreed to replace the draft image. The team lead passed this on.

| Place in Post 2 | Old | New |
|---|---|---|
| Opening line | "There may be help with the cost of a GED® and what comes next." | "No high school diploma? A GED® can open the doors of opportunity to higher paying jobs and access to more education. PCC can help you." |
| Main point | "There may be ways to lower the cost." | "No high school diploma? There may be help with the cost of a GED and what comes next." This keeps it different from the Facebook post. |
| Length | 603 characters | 675 characters |
| Image note | About the old draft | About the new version, which the Tester has not checked |

The rest of the caption, and the Facebook and LinkedIn posts, did not change.

**Do the new claims hold up?**

| Claim | Result | Where it is in `index.html` | Source |
|---|---|---|---|
| A GED can open the door to more education | Matches | Headline, and "Why earn a GED?" | https://www.pcc.edu/ged/ says many community colleges and universities accept it. Opened January 1, 2027 |
| A GED can open the door to higher paying jobs | Supported with "can", but not word for word | The headline says "a better job". "Why earn a GED?" says "More education often goes with higher pay", with $966 and $770 | PCC says many employers accept a GED, but I found nothing about pay on its GED page. The pay figures are from BLS, which refused my request again (error 403). They rest on the user's check on December 26, 2026 |
| PCC can help you | Matches. The page is more exact: it says PCC can help you get ready for the test | Pitch under the headline | https://www.pcc.edu/ged/, opened January 1, 2027 |

The pay figures compare people with and without a high school diploma. The page does not give a separate figure for people with a GED.

### The new image

The user asked for the flyer's graphic on the Instagram image (passed on by the team lead). It replaces the 24 small doors. I first made a new version with the 24 doors, but it was never committed, and this one replaced it.

- **Drawing:** the open door, mountain, sun, path, and floor light. The script copies the shapes straight from `flyer.html`, so it is the same graphic, only larger. `flyer.html` did not change.
- **Background:** PCC Turquoise behind the drawing, as on the flyer, so the navy door and white frame both show. The words sit on Panther Navy below it.
- **Easy to read:** all the words are white on navy (contrast 11.47, from Task 2). No words are on turquoise.
- **Words:** "No high school diploma? A GED® can open doors.", "j-p08.github.io/program-marketing", and "Student class project. Not an official PCC post."
- **Size:** 1080 x 1350. The web address and student note are the same size as in the 24-door version made earlier today, which is clearly larger than in the December 30 draft.
- **Checked:** I looked at it at full size and at 390 pixels wide, about the width of a phone. Nothing is cut off or overlapping, and both small lines are readable. I moved the drawing a little to the right so it looks balanced. I did not see it on a real phone.
- **No** PCC logo, and no username or folder path inside the file.
- **How it was made:** a small script and Chrome, with the font Instrument Sans from the canvas-design skill folder. Nothing was installed. The script is in a temporary folder, not in the project.
- **Design notes:** `design/design-philosophy.md` described the repeated doors, so I rewrote it, following the canvas-design skill.
- **Old version:** the December 30 draft is in git history, in commit `3607c65`. It is also still what people see online until the next upload.

### Test results (reopened, try 1)

All 89 tests passed on January 1, 2027, with no failures. I did not edit any tests. No test checks the picture itself, so the Tester needs to look at it.

### Before it was reopened: what changed in try 2

The Tester sent try 1 back with one fix: the LinkedIn post labeled calling PCC as the "First step", but PCC's GED page and the web page say step 1 is applying. All changes are in `posts.md`.

| Place | Old | New |
|---|---|---|
| Post 3, first line | "First step: Call PCC at 971-722-6255. Ask how to get started with GED® classes at Portland Community College (PCC)." | "Interested in GED® classes at Portland Community College (PCC)? Call PCC at 971-722-6255 and ask how to get started." |
| Post 3, main point | "The first step is to call PCC." | "Call PCC to ask how to get started." |
| Post 3, length | 457 characters | 458 characters |
| Post 3, last note | "First step" | "Calling PCC". It says not to label calling as the first step. |
| Post 2, image note | The Tester had not checked the image | The Tester checked it on January 1, 2027, and what they found. Using it is the user's decision. |

The Facebook and Instagram posts did not change in try 2.

### The user's decision (January 1, 2027, passed on by the team lead)

The posts should tell people to call PCC instead of applying. This came during try 1, before any Tester verdict.

**The posts now differ from step 1 on the web page, by the user's choice.** The web page and PCC's GED page both list "Apply to PCC" as step 1. PCC lists the phone number under "Get help", not as a step. So calling is this project's advice, not PCC's official step, and no post labels it as a step.

### What changed in try 1, and why

| Post | Change |
|---|---|
| Facebook | Added "To get started, call PCC at 971-722-6255." The link line is now "See what PCC offers:" instead of "See what PCC offers and how to get started:", so it does not compete with the call. |
| Instagram | Added "Questions about costs or getting started? Call PCC at 971-722-6255." The scholarship line did not change. |
| LinkedIn | Opened with (replaced in try 2) "First step: Call PCC at 971-722-6255. Ask how to get started with GED® classes at Portland Community College (PCC)." The list of steps is gone. The intake session facts stay. "See all four steps:" is now "See what PCC offers:". The main point is now calling PCC. |

### Test results (earlier try 2)

All 87 tests passed on January 1, 2027, including `test_calling_is_not_labeled_as_a_step`, which failed in try 1. I did not edit any tests. The 4 failures from try 1 are also gone, because the Tester updated those tests for the user's decision.

### New intake session dates: none listed

- **PCC's GED page** still lists only remote sessions from November 17 to December 9, with December 9 marked "last intake session". It says "No in-person sessions available."
- **PCC's sign-up form**, linked from that page, is titled for Winter 2027. It says: "Remote orientations for Winter term have concluded." It tells people to contact the navigator at their closest campus or email ged-group@pcc.edu. Source: https://forms.gle/Sbc4csuWH3UXEKdB6. I only opened it, and sent nothing.
- **PCC's information sessions page**, https://www.pcc.edu/ged/info-sessions/, shows no dates in its text. I did not open its "See details and register" link.
- **What this means:** the posts are still correct, because they give no dates. But people who call in January may have to wait for an intake session. The next application date PCC lists is March 17, for spring term.

### Earlier round (December 27, 2026): what was made, and why

Drafts only. Nothing was posted, and no social media account was opened. The user chose the platforms: Facebook, Instagram, and LinkedIn.

| Post | Date | Main point | Characters | Limit |
|---|---|---|---|---|
| Facebook | Tuesday, January 5, 2027 | A GED can help, and PCC can help you get ready | 457 | 63,206 |
| Instagram | Thursday, January 7, 2027 | Ways to lower the cost | 534 | 2,200 |
| LinkedIn | Tuesday, January 12, 2027 | The first step: Apply to PCC | 480 | 3,000 |

- The student project note comes right after the main point, because apps often hide the end of a post behind "more".
- The LinkedIn post also invites people to share the page.
- Class prices are left off, because the two price ranges are still an open question.
- The March 17 date is left off, because PCC does not give the year (see Task 1).

### How to try it

1. Open `posts.md`. The text to copy is inside the three boxes. The phone number is in all three.
2. Open `design/instagram-post-2.png` to see the new image. Look at it on a phone too, if possible.
3. In the project folder, run `python3 -B -m unittest tests/test_task6_posts.py`. All 16 should pass.

### Fact sources

One fact was added in the earlier tries: PCC's phone number. The claims in the new Instagram opening are in their own table above. I opened every source below on January 1, 2027. Each fact matches both its source and `index.html`. The advice to call is the user's choice, as explained above. Try 2 added no facts, so I did not open the sources again for it. The Tester also opened them today.

| Fact in the posts | Post | Where it is in `index.html` | Source | Date checked |
|---|---|---|---|---|
| A GED can open the door to a better job or college | Facebook | Headline | https://www.pcc.edu/ged/ (accepted by many employers, community colleges and universities) | January 1, 2027 |
| Many employers, community colleges and universities accept it in place of a diploma | Facebook | "Why earn a GED?", first paragraph | https://www.pcc.edu/ged/ | January 1, 2027 |
| PCC can help you get ready for the test | Facebook | Pitch under the headline | https://www.pcc.edu/ged/ | January 1, 2027 |
| Reading, writing, math, social studies and science | Facebook | "What PCC offers", first item | https://www.pcc.edu/ged/ | January 1, 2027 |
| Classes in person or online | Facebook | "What PCC offers", second item | https://www.pcc.edu/ged/ | January 1, 2027 |
| May qualify for a class fee waiver | Instagram | "What PCC offers", third item | https://www.pcc.edu/ged/ | January 1, 2027 |
| Ask about the waiver at the intake session | Instagram, LinkedIn | "How to get started", step 3, and "Can I get a fee waiver?" | https://www.pcc.edu/ged/ | January 1, 2027 |
| Free practice tests and free official GED tests may also be available | Instagram | "What PCC offers", third item | https://www.pcc.edu/ged/online/ (listed for online classes; the instructor explains eligibility) | January 1, 2027 |
| Scholarship: up to $1,500 toward PCC credit classes, after finishing the GED through PCC, limited number each year, eligibility rules apply | Instagram | "What PCC offers", fourth item | https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ (up to 16 each academic year) | January 1, 2027 |
| PCC's GED phone number is 971-722-6255 | All | "How to get started", "Questions?" line | https://www.pcc.edu/ged/ ("Get help") | January 1, 2027 |
| Getting started includes an intake session | LinkedIn | "How to get started", step 3 | https://www.pcc.edu/ged/ | January 1, 2027 |
| At intake: meet the Adult Ed Navigator and learn about class options | LinkedIn | "How to get started", step 3 | https://www.pcc.edu/ged/ | January 1, 2027 |
| Student class project, not official | All | Top note and footer | Not a PCC fact. See `SPEC.md` | January 1, 2027 |

### Checked on January 1, 2027

- **Tests:** see "Test results (reopened, try 1)" above.
- **Posts:** there are exactly three. Each has its own main point, a platform, a date on the right weekday, and the full web address once. None has a student story.
- **Length:** Facebook 477, Instagram 675, and LinkedIn 458 characters, counted by a script. All are under their limits.
- **Limits:** LinkedIn's help page says 3,000 (https://www.linkedin.com/help/linkedin/answer/a528176). Meta's developer page for Instagram says 2,200 (https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media).
- **Web page:** the live page is identical to `index.html`, and `index.html` opens in Chrome.
- **Image:** see "The new image" above.

### Unsure about

- **Facebook's limit.** I did not check 63,206 today. The Tester's notes in `tests/test_task6_posts.py` say it was not found on a page from Meta. The post is 477 characters.
- **The old image is public.** It is in the GitHub project and opens at the web address. The new one is only on this computer until the next upload. The Tester has not checked the new one.
- **"Higher paying jobs."** This is stronger than the web page's "a better job". See the claims table above.
- **How the posts look.** I did not preview them in any app.
- **Mixed messages.** The posts say to call, but the web page they link to says to apply first. The flyer and the video script were changed to calling later on January 1, 2027 (see Tasks 5 and 7).
- **Phone hours.** I did not look up when PCC answers this number, and I did not call it. PCC is closed through January 3, 2027, before the first post's date.
- **The name GED®.** PCC's website says it "may not be used without permission". This is still an open question in `work/status.md`.
- **Before posting.** Get the user's yes, and check PCC's GED page again that day.

## Task 7: Write the video script (new round, try 1)

**Files changed:** `video-script.md`, `work/build-notes.md`, and this task's status in `work/tasks.md`.

**Date:** January 1, 2027

**Result:** the script now tells people to call PCC instead of applying, and the voice says the phone number. It is still only a script. Nothing was filmed, recorded for use, or uploaded.

### The user's decisions (January 1, 2027, passed on by the team lead)

1. The video should say to call PCC, like the flyer and posts.
2. The voice should say the phone number. The user saw the exact ending and chose it.

The Done means asks for "the first step". Here that is the user's chosen action, calling PCC. The script does not label calling as the first step, because PCC's GED page and `index.html` list applying as step 1.

### What changed in `video-script.md`

| Place | Old | New |
|---|---|---|
| Main point | "The first step is to apply." | "To get started, call PCC." |
| Part 4, name | "The first step" | "Call PCC" |
| Part 4, said (and the read-aloud copy) | "Your first step: Apply to PCC. To see how to get started, visit the web page on your screen." | "Ready to start? Call PCC at 971-722-6255. Or visit the web page on your screen." |
| Part 4, on screen | "First step: Apply to PCC" and the web address | "Ready to start? Call PCC", then 971-722-6255 as the largest words, then the web address. All stay up for all 9 seconds. |
| Notes for making the video | | Two new notes: "Phone number" and "Calling PCC" |

The word count went from 70 to 66, and the instructions for reading aloud now cover the phone number. Parts 1 to 3 and all the part times did not change.

### Is the number spoken or shown? Both

**Why the choice changed:** I first had the number on screen only, because saying it made the script too long with the ending I had then. The Tester found nothing to fix, but pointed out that people who only listen would never hear the number, and suggested a shorter ending that leaves room for it. The user chose that ending.

### Timing (Mac voice, each digit spoken)

| Part | Time in the script | Default speed | Calm pace |
|---|---|---|---|
| 1 | 4 seconds | 3.1 | 3.5 |
| 2 | 14 seconds | 12.6 | 13.9 |
| 3 | 3 seconds | 2.4 | 2.6 |
| 4 | 9 seconds | 8.2 | 9.0 |
| **Whole script** | **30 seconds** | **26.4** | **29.0** |

- The whole script stays under 30 seconds at both speeds. "Calm pace" is `say -r 150`, the same as the test.
- **Part times:** I left them alone. Part 4 uses all 9 of its seconds at a calm pace, but no other part has a full second to give it. Part 1 has about 0.5 to spare, Part 2 about 0.1, and Part 3 about 0.4.
- **Word count:** 66, with the phone number as one word. Counting each digit as a word gives 75. Both are inside 65 to 80.
- The sound files are in a temporary folder outside the project.
- **A person must still time it.** The Mac voice is only an estimate, and the user's December 27, 2026 timing was for the old words.

### Fact sources (January 1, 2027)

One fact was added: the phone number. I opened PCC's GED page today. Every fact also matches `index.html`.

| Fact in the script | Part | Source | Date checked |
|---|---|---|---|
| A GED can open the door to a better job or college | 1 | https://www.pcc.edu/ged/ (accepted by many employers, community colleges and universities) | January 1, 2027 |
| PCC has classes to help you get ready for the GED test, in the five subjects, in person or online | 2 | https://www.pcc.edu/ged/ | January 1, 2027 |
| You may qualify for a class fee waiver | 3 | https://www.pcc.edu/ged/ | January 1, 2027 |
| PCC's GED phone number is 971-722-6255 | 4 | https://www.pcc.edu/ged/ ("Get help") | January 1, 2027 |

### Tests that now fail (for the Tester)

90 of 92 tests passed. These 2, both in `tests/test_task7_script.py`, fail because the voice now says the number. I did not edit any tests. The Tester had already updated this file for the change to calling.

| Test | Why it fails |
|---|---|
| `test_ends_with_first_step_and_web_address` | It expects the last part to start with "Ready to start? Call PCC at the number shown." |
| `test_facts_are_on_the_web_page` | One part only: it expects "Call PCC at the number shown" in the script. |

### How to try it (January 1, 2027)

Open `video-script.md`. Read "Just the words" aloud at a calm pace with a timer. Say the phone number one digit at a time. It should take 25 to 30 seconds.

### Unsure about (January 1, 2027)

- **A real person's pace.** Nobody has timed the new words yet.
- **A tight ending.** Someone who reads slower than the Mac voice's calm pace could go past 30 seconds.
- **How it looks.** The screen ideas have not been drawn. Part 4 now has three things to read, plus captions and the student note, so check it on a phone if the video is ever made.
- **Mixed messages.** The video says to call, but the web page it shows says step 1 is to apply.
- **Callers in January.** PCC is closed through January 3, 2027, and lists no new intake sessions (see Task 6).

## Task 7, earlier round (December 27, 2026)

The notes below are about the old words, which said "Your first step: Apply to PCC".

**Files changed:** `video-script.md` (new), `work/build-notes.md`, and this task's status in `work/tasks.md`. `index.html` did not change.

**Date:** December 27, 2026

### What was made, and why

A script only. Nothing was filmed, recorded for use, edited, or uploaded.

- **Classes come early and get the most time.** One of the three readers did not mention them after reading the page. The script both says and shows that PCC classes help people get ready for the GED test.
- **The web address is shown, not read aloud.** It is long and hard to follow by ear. The voice says "visit the web page on your screen", and the address stays up for all 9 seconds of the last part. It is shown without `https://` and the last `/` so it is shorter to read and type. That short version opens the live page.
- **Left out:** class prices (the two ranges are still an open question), the March 17 date, and intake session dates.
- **Left out to keep it short:** the free tests and the scholarship.

### Word count and timing

A script counted the words between spaces in the "What is said" column. The plain-text version has exactly the same words.

| Part | Words | Time in the script | Mac voice, default speed | Mac voice, slower |
|---|---|---|---|---|
| 1 | 12 | 4 seconds | 3.1 | 3.5 |
| 2 | 31 | 14 seconds | 12.6 | 13.9 |
| 3 | 8 | 3 seconds | 2.4 | 2.6 |
| 4 | 19 | 9 seconds | 6.2 | 6.8 |
| **Total** | **70** | **30 seconds** | **24.4** | **26.9** |

- "GED" and "PCC" count as one word each. Counting every letter as a word gives 78, still inside 65 to 80.
- The totals come from reading the whole script in one go, so they differ a little from the parts added up.
- **Method:** `say -o` wrote the speech to a temporary file outside the project, and `afinfo` gave its length. "Slower" is `say -r 150`. The temporary file was removed.
- This is an estimate, not proof. At its default speed, the Mac voice finishes just under 25 seconds. A calm pace fits 25 to 30.

### Fact sources

No new facts were added. PCC's website was not opened again for this task. The original sources are in the Task 1 table.

| In the script | Part | Where it is in `index.html` |
|---|---|---|
| A GED can open the door to a better job or college | 1 | Headline |
| PCC has classes to help you get ready for the GED test | 2 | Pitch under the headline, and "What PCC offers", first item |
| Reading, writing, math, social studies and science | 2 | "What PCC offers", first item |
| In person or online | 2 | Pitch, and "What PCC offers", second item |
| You may qualify for a class fee waiver | 3 | "What PCC offers", third item, and "Can I get a fee waiver?" |
| First step: Apply to PCC | 4 | "How to get started", step 1 |
| The web page shows how to get started | 4 | "How to get started" |
| Student class project, not official | All | Top note and footer |

### How to try it

Open `video-script.md`. Read "Just the words" aloud at a calm pace with a timer. It should take 25 to 30 seconds.

### Unsure about

- **A real person's pace.** No person has timed it yet.
- **How it looks.** The screen ideas have not been drawn, so nobody has checked that the address is easy to read on a phone.

### Practice run of the loop (December 28, 2026, try 1)

The user asked to send this finished task through the loop again.

- **Files changed:** `work/build-notes.md` (this note) and Task 7's status in `work/tasks.md`. `video-script.md` did not change, because it already meets the Done means.
- **Timing:** the script still has 70 spoken words. The user reported on December 27, 2026 that it takes 25 to 30 seconds to read aloud. This settles "A real person's pace" above.
- **Facts:** each one still matches `index.html`. I also opened [PCC's GED page](https://www.pcc.edu/ged/) on December 28, 2026. It supports the class subjects, in person or online, the possible fee waiver, and applying first.
- **Tests:** 14 of the 15 tests in `tests/test_task7_script.py` passed. `test_shown_address_opens_the_page` failed with a 404. This is expected, because the user made the project private on December 27, 2026.
- **App check:** `index.html` can be read and has its headline and text. I did not open it in a browser. It did not change.
- **How to try it:** same as above. The web address will not open while the page is offline.
