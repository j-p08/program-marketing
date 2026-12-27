# Test report

- **Task:** 1. Check every fact on the page
- **Try:** 2 out of 3
- **Date:** December 26, 2026
- **Answer:** Pass
- **Reason:** Both problems from try 1 are fixed, and every fact on the page matches its source. The pay figures rest on the user's own check of the BLS website, not on mine.

## Checks

| Done means point | Result | What I saw |
|---|---|---|
| 1. Every PCC fact matches PCC's website | **Yes** | I opened PCC's pages again and compared them with the whole current page. Everything matches. See "PCC facts" below. |
| 2. Every other fact matches a trusted source: GED test price | **Yes** | GED.com's Oregon page and PCC's testing page both say $44 per subject. PCC says there are four subjects, and 4 x $44 = $176. GED.com also says you pay for the test online when you schedule it. |
| 2. Every other fact matches a trusted source: pay figures | **Yes, checked by the user.** I could not check it myself. | The Bureau of Labor Statistics (BLS) website blocked automated requests on try 1, so I did not try again. The team lead reports that the user compared $966, $770, 2025, full-time, and age 25 and older with the BLS page and answered "Numbers match" on December 26, 2026. |
| 3. Build notes list each fact with its source link and date | **Yes** | The missing row, "You pay for the tests separately from your classes", is there with two sources that support it. I found a source for every other fact on the page. The notes give December 26, 2026 as the date for all of them. |
| 4. Any fact without a source is removed | **Yes** | The SNAP and DHS sentence is gone from `index.html`. I found no fact on the page without a source. |

### Fixes from try 1

1. **SNAP and DHS sentence:** fixed. The words no longer appear in `index.html`. In the build notes they appear only in the record of what changed. I found no mention of them on PCC's GED, online classes, scholarship, CASAS, or testing pages.
2. **Missing source row:** fixed.

### PCC facts

| Fact on the page | Result | What PCC says |
|---|---|---|
| Classes cost $37 to $158 | Yes | GED page and online classes page |
| Fees run from $60 to $190 per term, depending on schedule | Yes | GED page |
| Some classes need a textbook | Yes | GED page |
| The class schedule lists the cost of each class | Yes | GED page. I also opened one winter class, ABE 0787, and it shows its fee. |
| You may qualify for a fee waiver; ask at intake; apply each term | Yes | GED page |
| Free practice tests and official tests may be available; ask your instructor when you start class | Yes | Online classes page |
| Scholarship: up to $1,500, credit classes, limited number, rules apply | Yes | Scholarship page: up to $1,500 over two terms, up to 16 a year |
| Apply online; spring applications in by March 17 | Yes | GED page. Its "Apply now" link goes to the same address as ours. No year is given. |
| CASAS reading and math tests, on campus or remote, Windows computer | Yes | GED page and CASAS page |
| The tests show which classes fit you | Yes | ABE 0787 recommends certain CASAS scores |
| Intake session, navigator, class options, help registering, pay when you register | Yes | GED page |
| 971-722-6255 and ged-group@pcc.edu | Yes | GED page. The phone and email links use the same number and address. |
| Class subjects; in person or online; who accepts a GED; trademark | Yes | GED page |

### "Never" rules

I found no PCC logo, form, password, API key, or private personal information in the page or build notes. The phone and email are PCC's public contacts. I found no invented facts.

## What to fix

Nothing

## Needs a person

- Decide whether to keep both class price ranges. This is question 4 in `work/status.md`. Both match PCC's website, so it is a choice about clarity, not a mistake, and it does not block this pass. If the wording changes, that part needs to be checked again.

## Other notes

These did not affect the answer.

- **Application page could confuse readers.** PCC's application page says the process is different for "Community Education/non-credit" courses and asks those students not to apply there. PCC also calls Adult Education a non-credit program. But PCC's GED page sends GED students to this same application, so our link is right. A reader who is unsure can call PCC.
- The large price, "$37 to $158", is the lower of PCC's two ranges. Someone who reads only the large text could expect to pay less than they will.
- The scholarship is only for people who finished their GED within the last year. The page links to the rules but does not say this.
- PCC has not posted new intake dates. The last one listed was December 9. The page sends people there for "the next dates".
- PCC is closed December 19, 2026 through January 3, 2027. Applications sent during that time are processed starting January 4.
- The March 17 date will need an update after spring sign-ups.
