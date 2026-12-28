# Tasks

Written by the Planner from `SPEC.md`. Updated December 25, 2026. The finish date is January 3, 2027.

Do the tasks in order, one at a time. The one exception is Task 4: while you wait for readers to answer, Tasks 5 to 7 can go ahead.

A first version of the web page, `index.html`, already has all five parts from the spec. Tasks 1 and 2 check it and fix what is wrong.

| Task | Target date |
|---|---|
| 1. Check the facts | December 26 |
| 2. Check the links, look, and phone layout | December 27 |
| 3. Put the page online | December 28 |
| 4. Ask three readers | Start December 28, finish by January 1 |
| 5. Make the flyer | December 30 |
| 6. Write the posts | December 31 |
| 7. Write the video script | January 2 |

**If time runs short:** drop Task 7 first, then Task 6.

**Before calling the project finished:** the team lead checks the "Done means" list in `SPEC.md` and asks the user for a yes.

## Task list

1. **Check every fact on the page**
   - **Goal:** Make sure every fact in `index.html` is correct and has a source.
   - **Done means:**
     - [x] Every PCC fact matches PCC's website. This includes prices, fee waivers, dates, steps, phone, email, and the scholarship.
     - [x] Every other fact, such as the pay figures and the GED test price, matches a trusted source.
     - [x] `work/build-notes.md` lists each fact with its source link and the date it was checked.
     - [x] Any fact without a source is removed from the page.
   - **Depends on:** None
   - **Status:** done

2. **Check the page's links, look, and phone layout**
   - **Goal:** Make `index.html` match the spec and work well on a phone.
   - **Done means:**
     - [ ] All five page parts in `SPEC.md` are there: headline and pitch, what PCC offers (with ways to lower the cost), four steps, a button to PCC's GED page, and three cost questions.
     - [ ] Every web link opens the right page, and the phone and email links use the right number and address.
     - [ ] At 375 pixels wide, all text is readable, nothing is cut off, and there is no sideways scrolling.
     - [ ] The main colors are the four in `SPEC.md`, and text is easy to read against its background.
     - [ ] The page is one HTML file with its CSS inside it.
     - [ ] The page says it is a student project, has no PCC logo, and has no form.
   - **Depends on:** 1
   - **Status:** todo

3. **Put the page online**
   - **Goal:** Publish the page on GitHub Pages so anyone can open it.
   - **Done means:**
     - [ ] Human gate: the user said yes before anything was uploaded to GitHub, the project was made public, or GitHub Pages was turned on.
     - [ ] If GitHub Pages was too hard, the user was asked before switching to Google Sites.
     - [ ] The page opens in a private browser window without signing in.
     - [ ] The online page shows the same words as the version that passed Task 2.
     - [ ] The final web address is written in `work/build-notes.md`.
   - **Depends on:** 1, 2
   - **Status:** todo

4. **Ask three people to read the page**
   - **Goal:** Find out if readers can say what PCC offers and what to do first.
   - **Done means:**
     - [ ] `reader-questions.md` has a short message the user can send, with the web address and two questions: "What does PCC offer?" and "What would you do first?"
     - [ ] Human gate: the user contacted the readers. No agent contacted anyone.
     - [ ] The user reports that three people read the page and answered both questions correctly.
     - [ ] No reader's name or personal details are saved in the project.
     - [ ] If a reader was confused, the page got one round of wording fixes, and the user said yes before the new version was uploaded. If it was still unclear after that, the user was asked what to do.
   - **Depends on:** 3
   - **Status:** todo

5. **Make the flyer**
   - **Goal:** Make a one-page flyer, `flyer.pdf`, with a QR code that opens the web page.
   - **Done means:**
     - [ ] Human gate: the user said yes before any tool was installed to make the PDF or QR code.
     - [ ] `flyer.pdf` is one letter-size page, and all text is readable when printed.
     - [ ] It has a headline, what PCC offers, the first step, and the web address.
     - [ ] Scanning the QR code with a phone opens the page.
     - [ ] Every fact matches the web page, and the colors match `SPEC.md`.
     - [ ] It says it is a student project and has no PCC logo.
   - **Depends on:** 3
   - **Status:** todo

6. **Write three social media posts**
   - **Goal:** Write three posts in `posts.md` that send people to the web page.
   - **Done means:**
     - [ ] There are exactly three posts, and each has its own main point.
     - [ ] Each post has a platform, a date, and the web address.
     - [ ] Each post fits its platform's length limit.
     - [ ] Every fact matches the web page.
     - [ ] There are no student stories, real or made up.
     - [ ] Human gate: nothing was posted without a yes from the user.
   - **Depends on:** 3
   - **Status:** todo

7. **Write the video script**
   - **Goal:** Write a script for a 30-second video in `video-script.md`.
   - **Done means:**
     - [ ] It takes 25 to 30 seconds to read aloud, about 65 to 80 words.
     - [ ] It shows what is said and what is on screen for each part.
     - [ ] It ends with the first step and the web address.
     - [ ] Every fact matches the web page.
     - [ ] It is only a script. Nothing was filmed or edited.
   - **Depends on:** 3
   - **Status:** todo
