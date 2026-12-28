# Test report

- **Task:** 5, Make the flyer
- **Try:** 1 out of 3
- **Date:** December 27, 2026

**In short:** everything an agent can check passes. The one thing left is a scan with a real phone, which only the user can do.

## Done means

| Done means point | Pass or fail | What I saw |
|---|---|---|
| Human gate: yes before any tool was installed | Pass | The Builder says nothing was installed. I found no new files from this evening in the usual app and tool folders. Chrome and the Mac's built-in tools are enough to make the flyer: I rebuilt the PDF with Chrome in a temporary folder, and it looked identical. |
| One letter-size page, readable when printed | Pass | 1 page, 8.5 x 11 inches. All text is at least 0.45 inch from the edge. The smallest text is 12pt. I looked at pictures of the PDF in color and in black and white: nothing is cut off or overlapping, and all text is easy to read. I did not print it on paper. |
| Headline, what PCC offers, first step, web address | Pass | All four are there. |
| Scanning the QR code with a phone opens the page | Fail: Could not check | An agent has no phone. The Mac's built-in QR reader read the code from pictures of the finished PDF, in color and black and white, at three sizes. Each time it gave exactly `https://j-p08.github.io/program-marketing/`. That address opens the live page, which matches `index.html`. No problem was found. |
| Facts match the web page, colors match `SPEC.md` | Pass | Every fact and number on the flyer is on the web page. I also compared the offers, first step, and phone number with three PCC pages today, and they agree. All four colors are in the PDF with the exact values. |
| Says it is a student project, no PCC logo | Pass | The note is in bold at the bottom. The only pictures are the door drawing and the QR code. |

## Tests I ran

All 17 tests passed.

| Test | New or old | Result |
|---|---|---|
| `tests/test_task5_flyer.py`: page size, edge space, text size, words, facts, numbers, colors, QR code, live page, student note, no picture files, no username or folder path (13 tests) | New | Pass |
| `tests/test_task3_online.py`: the page is online and unchanged (4 tests) | Old | Pass |

## What to fix

Nothing

## Needs a person

1. Open `flyer.pdf` and print one copy at 100% ("Actual size").
2. Check that nothing is cut off and the text is easy to read.
3. Point a phone camera at the QR code on the paper and tap the link. It should open `https://j-p08.github.io/program-marketing/`, with the headline "Your GED® can open the door to a better job or college."

If you can't print now, scanning the code from the computer screen checks the Done means point. Print one copy before handing any out.

If it works, every Done means point is met. If it does not, note what the phone showed so the Builder can fix it.

## Other notes

- **Prices:** class prices are left off on purpose, because showing PCC's two price ranges is still an open question.
- **Paper color:** the background is plain white, not Glacier White, to save ink. I did not count this as a problem.
- **GED name:** PCC's website says GED® "may not be used without permission". The flyer and the web page both use the name with a trademark note. This is worth asking the teacher about before handing out copies widely.
- **After printing:** paper copies can't be updated if a fact or the web address changes.
- **If the web page changes in Task 4:** the "live page" test will fail until the new version is uploaded, and the flyer's facts will need another check.

## Verdict

Escalate. A real phone scan is a Done means point that only a person can check. Everything else passes, and there is nothing for the Builder to fix.
