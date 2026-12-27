# Test report

- **Task:** 2. Check the page's links, look, and phone layout
- **Try:** 1 out of 3 (counted again after the user's decisions)
- **Date:** December 26, 2026
- **Answer:** Pass
- **Reason:** Every Done means point is a Yes, and no "Never" rule is broken. The BLS link rests on the user's own check, not mine.

## Checks

| Done means point | Result | What I saw |
|---|---|---|
| 1. All five page parts are there | **Yes** | Headline and pitch; "What PCC offers" with "Help with costs"; four numbered steps; the "Visit PCC's GED page" button at the top and bottom; three cost questions. |
| 2. Every web link opens the right page, and the phone and email links are right | **Yes** | I opened four of the five web addresses today, and each was the right page. The user checked the fifth (BLS). The phone and email match PCC's GED page. See "Links" below. |
| 3. At 375 pixels wide, text is readable, nothing is cut off, no sideways scrolling | **Yes** | Chrome reported a true width of 375, and the content was also 375 wide. That stayed true with the page's `overflow-x: clip` rule turned off. The page did not scroll sideways, and no text or box crossed the edge. The smallest text is 15px. I looked at the whole page from top to bottom and saw nothing cut off or overlapping. |
| 4. Main colors are the four in `SPEC.md`, and text is easy to read | **Yes** | All four color codes match, and the text and backgrounds use only those four. Navy with white is 11.47 to 1, and gray with white is 6.71. Turquoise with white is 3.69, which is enough because it is used only for text 24px or larger. The door drawing adds a few other shades. |
| 5. The page is one HTML file with its CSS inside it | **Yes** | `index.html` is the only page file, and all its CSS is inside it. The Google font link is gone. While loading, the page requested only `index.html` itself, and nothing from any other site. |
| 6. Says it is a student project, no PCC logo, no form | **Yes** | The student project note is at the top and bottom. The only picture is the door drawing. There are no forms, input boxes, image files, or scripts. |

### The new font

- This computer now shows all the text I sampled in Trebuchet MS.
- I looked at the whole page at 1280 pixels wide (computer size). Nothing was cut off or out of place.
- Some devices may not have Trebuchet MS, so I also tried Arial, the next font in the list. Nothing crossed the edge at 375 or 1280, and the whole page looked fine at 375.
- In Trebuchet MS, nothing crossed the edge at 320 or 768 pixels either.

### Links

| Link | Result | What opened |
|---|---|---|
| https://www.pcc.edu/ged/ (used three times) | Yes | "Adult Education & GED Test Prep at PCC" |
| https://www.pcc.edu/ged/pcc-ged-completer-scholarship/ | Yes | "PCC GED Completer scholarship" |
| https://connect.pcc.edu/portal/app_login | Yes | "Panther Portal Login Page". PCC's GED page links to the same address. |
| https://www.pcc.edu/testing/casas-placement-testing/ | Yes | "CASAS placement testing" |
| https://www.bls.gov/careeroutlook/2026/data-on-display/education-pays.htm | Yes, checked by the user | On December 26, 2026, the user was asked to click it and say whether it opens the BLS page with the pay numbers. The user answered, "Yes, it opens". BLS blocks our automated requests, so I did not open it. |
| Phone 971-722-6255 | Yes | Same number as PCC's GED page. I did not call it. |
| Email ged-group@pcc.edu | Yes | Same address as PCC's GED page. I did not send an email. |

### Words and facts

No words or facts changed since the last commit. Everything from `<body>` down is identical. The only two changes are the removed Google font link and "Outfit" removed from the font list.

### "Never" rules

I found no PCC logo, passwords, API keys, or private personal information.

## What to fix

Nothing

## Needs a person

Nothing

## Other notes

These did not affect the answer.

- I tested in Chrome on a computer, not on a real phone or in Safari.
- On a phone, the answer "$44 each, or $176 for all four" leaves the word "four" alone on a second line. It is still easy to read.
- Whether to keep both class price ranges is still an open question for the user in `work/status.md`. It is not part of this task.
