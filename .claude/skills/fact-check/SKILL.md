---
name: fact-check
description: check every fact on a flyer, website or script for accuracy
---

# Fact check

A fact is anything that could be wrong: prices, dates, steps, phone numbers, emails, class details, pay figures, and rules about who qualifies.

## Who does what

- **Builder:** check the facts, fix the ones your task covers, and record the sources.
- **Tester:** open the sources yourself. The build notes are not proof. Report problems in `work/test-report.md`.

## Steps

1. Read the whole piece and list every fact, including small print and words in pictures.
2. Open a trusted source for each fact today:
   - **PCC facts:** pcc.edu, starting with https://www.pcc.edu/ged/
   - **GED test prices and rules:** ged.com, on the Oregon page
   - **Pay figures:** bls.gov (U.S. Bureau of Labor Statistics)
3. Make sure the source is about the same program, place, and year.
4. Compare the numbers and the meaning. Watch for lost words like "may", "up to", and "limited number".
5. For the flyer, posts, and script, also check that each fact matches `index.html`.
6. Give each fact one result:
   - **Matches:** keep it.
   - **Wrong, or no source found:** the Builder corrects or removes it. The Tester reports it.
   - **Could not check:** say why, and ask the user to check it in their own browser.
7. If two trusted sources disagree, or a date has passed, tell the user.

## Record it

The Builder adds each fact to the task's "Fact sources" table in `work/build-notes.md`:

| Fact | Source | Date checked |
|---|---|---|
| GED tests cost $44 each in Oregon | https://www.ged.com/policies/oregon.html | December 28, 2026 |

If the user checked it, write "by the user" after the date.

## Examples

- **Good:** "Apply for a scholarship of up to $1,500." PCC's scholarship page says "up to $1,500", and the notes list the link and date.
- **Bad:** "You may qualify for a fee waiver if you receive SNAP." PCC says this about its Spanish GED program, not the program on our page.

## Never

- Never guess, invent a fact, or rely on memory.
- Never mark a fact as checked if you did not open its source, unless the user checked it.
- Never try to get around a website that blocks you.
- Never use a blog, an ad, or an AI answer as a source.
- Never edit the page, flyer, posts, or script if you are the Tester.
