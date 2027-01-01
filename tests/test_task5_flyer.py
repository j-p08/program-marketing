# Checks Task 5: "Make the flyer".
# How to run it, from the project folder (needs a Mac and internet):
#   python3 -B -m unittest discover -s tests -v
#
# These tests only read. They use tools built into macOS: osascript, PDFKit and
# the built-in QR code reader. Nothing is sent to an online QR service.
#
# They cannot prove that a real phone scans the code, or that a paper copy looks
# right. A person has to check those two things.
#
# Updated January 1, 2027: the user decided the flyer should tell people to call
# PCC instead of applying. PCC's own step 1 is still "Apply to PCC", so the flyer
# must not label calling as a step. The user also chose a new headline that is not
# on the web page word for word, so its meaning is matched to words on the page.

import getpass
import json
import os
import re
import subprocess
import unittest
import zlib
from html.parser import HTMLParser

URL = "https://j-p08.github.io/program-marketing/"
PHONE = "971-722-6255"  # PCC's public GED number, on https://www.pcc.edu/ged/
HEADLINE = "No high school diploma? A GED® can open doors."
PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(PROJECT, "flyer.pdf")
SOURCE = os.path.join(PROJECT, "flyer.html")
PAGE = os.path.join(PROJECT, "index.html")

# Reads the PDF, draws it as a picture in memory, and reads any QR code in it.
READER = r"""
ObjC.import('PDFKit'); ObjC.import('AppKit'); ObjC.import('CoreImage');
function run(args) {
  var doc = $.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(args[0]));
  var page = doc.pageAtIndex(0), box = page.boundsForBox(0);
  var out = {pages: Number(doc.pageCount), width: box.size.width, height: box.size.height,
             text: ObjC.unwrap(page.string), details: ObjC.unwrap(doc.documentAttributes.description),
             boxes: [], qr: {}};
  var length = Number(page.numberOfCharacters);
  for (var i = 0; i < length; i++) {
    var b = page.characterBoundsAtIndex(i);
    if (b.size.width > 0) out.boxes.push([b.origin.x, b.origin.y, b.size.width, b.size.height]);
  }
  [1, 2, 4].forEach(function (scale) {
    var w = Math.round(box.size.width * scale), h = Math.round(box.size.height * scale);
    var rep = $.NSBitmapImageRep.alloc.initWithBitmapDataPlanesPixelsWidePixelsHighBitsPerSampleSamplesPerPixelHasAlphaIsPlanarColorSpaceNameBytesPerRowBitsPerPixel(
      null, w, h, 8, 4, true, false, $.NSCalibratedRGBColorSpace, 0, 0);
    var ctx = $.NSGraphicsContext.graphicsContextWithBitmapImageRep(rep);
    $.NSGraphicsContext.saveGraphicsState;
    $.NSGraphicsContext.setCurrentContext(ctx);
    $.NSColor.whiteColor.set;
    $.NSRectFill($.NSMakeRect(0, 0, w, h));
    $.CGContextScaleCTM(ctx.CGContext, scale, scale);
    page.drawWithBoxToContext(0, ctx.CGContext);
    $.NSGraphicsContext.restoreGraphicsState;
    var color = $.CIImage.alloc.initWithBitmapImageRep(rep);
    var mono = $.CIFilter.filterWithName('CIPhotoEffectMono');
    mono.setValueForKey(color, 'inputImage');
    var finder = $.CIDetector.detectorOfTypeContextOptions(
      'CIDetectorTypeQRCode', $(), $({CIDetectorAccuracy: 'CIDetectorAccuracyHigh'}));
    [['color', color], ['black and white', mono.valueForKey('outputImage')]].forEach(function (p) {
      out.qr[p[0] + ' ' + 72 * scale + ' dpi'] = ObjC.unwrap(finder.featuresInImage(p[1])).map(
        function (q) { return ObjC.unwrap(q.messageString); });
    });
  });
  return JSON.stringify(out);
}
"""


def squash(text):
    """Remove all spaces and picture markers, so line breaks do not matter."""
    return re.sub(r"[\s\ufffc]+", "", text)


class Words(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip, self.found = 0, []

    def handle_starttag(self, tag, attrs):
        if tag in ("head", "style", "script"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("head", "style", "script"):
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.found.append(data)


def words(path):
    reader = Words()
    with open(path, encoding="utf-8") as f:
        reader.feed(f.read())
    return squash("".join(reader.found))


class Flyer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        result = subprocess.run(["osascript", "-l", "JavaScript", "-", PDF],
                                input=READER.encode(), stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, timeout=90)
        if result.returncode != 0:
            raise RuntimeError(result.stderr.decode())
        cls.pdf = json.loads(result.stdout.decode())
        cls.text = squash(cls.pdf["text"])
        with open(PDF, "rb") as f:
            cls.raw = f.read()
        cls.streams = b""
        for part in re.findall(rb"stream\r?\n(.*?)endstream", cls.raw, re.S):
            try:
                cls.streams += zlib.decompressobj().decompress(part) + b"\n"
            except zlib.error:
                pass
        with open(SOURCE, encoding="utf-8") as f:
            cls.source = f.read()

    def has(self, *phrases):
        for phrase in phrases:
            with self.subTest(phrase=phrase):
                self.assertIn(squash(phrase), self.text)

    def test_one_letter_size_page(self):
        self.assertEqual((self.pdf["pages"], self.pdf["width"], self.pdf["height"]), (1, 612, 792))

    def test_text_stays_away_from_the_paper_edge(self):
        # 0.45 inch: most home printers cannot print closer than about 0.25 inch.
        edge = 0.45 * 72
        self.assertGreater(len(self.pdf["boxes"]), 700)
        for x, y, w, h in self.pdf["boxes"]:
            self.assertTrue(x >= edge and y >= edge and x + w <= 612 - edge and y + h <= 792 - edge,
                            (x, y, w, h))

    def test_smallest_text_is_12_point_or_more(self):
        sizes = [float(n) for n in re.findall(r"(?:font-size:|font:)\s*([\d.]+)pt", self.source)]
        self.assertTrue(sizes)
        self.assertGreaterEqual(min(sizes), 12)

    def test_pdf_has_the_same_words_as_its_source(self):
        self.assertEqual(self.text, words(SOURCE))

    def test_headline_offer_first_step_and_address(self):
        self.assertEqual(re.findall(r"<h1>(.*?)</h1>", self.source), [HEADLINE])
        self.assertTrue(self.text.startswith(squash(HEADLINE)))
        self.has(HEADLINE,
                 "What PCC offers", "Ready to start? Call PCC " + PHONE, URL)

    def test_box_says_to_call_pcc(self):
        box = re.search(r'<section class="start">(.*?)</section>', self.source, re.S).group(1)
        self.assertEqual(re.findall(r"<h2>(.*?)</h2>", box), ["Ready to start? Call PCC"])
        self.assertIn('href="tel:+1{}">{}</a>'.format(PHONE.replace("-", ""), PHONE), box)
        # The link must be in the PDF too, and no other number may be linked or shown.
        self.assertEqual(set(re.findall(rb"tel:[^)\s]*", self.raw + self.streams)),
                         {b"tel:+1" + PHONE.replace("-", "").encode()})
        shown = re.findall(r"(?:\+?1[-. ]*)?\(?\d{3}\)?[-. ]*\d{3}[-. ]*\d{4}", self.pdf["text"])
        self.assertEqual(shown, [PHONE, PHONE])  # in the box and in the small print

    def test_does_not_say_to_apply_to_pcc_or_call_it_a_step(self):
        text = re.sub(r"\s+", " ", self.pdf["text"])
        # The only "apply" allowed is in the scholarship sentences.
        for words_allowed in ("you can apply for a scholarship of up to $1,500", "Eligibility rules apply."):
            self.assertIn(words_allowed, text)
            text = text.replace(words_allowed, "")
        self.assertIsNone(re.search(r"\bappl(y|ying|ied|ies|ication)|\badmissions?\b", text, re.I))
        self.assertIsNone(re.search(r"\bfirst step\b|\bstep (1|one)\b", text, re.I))

    def test_qr_code_holds_the_web_address(self):
        self.assertEqual(len(self.pdf["qr"]), 6)
        for picture, found in self.pdf["qr"].items():
            with self.subTest(picture=picture):
                self.assertEqual(found, [URL])

    def test_web_address_opens_this_page(self):
        live = subprocess.run(["curl", "-q", "-fsS", "--max-time", "30", URL],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.assertEqual(live.returncode, 0, live.stderr.decode())
        with open(PAGE, "rb") as f:
            self.assertEqual(live.stdout, f.read())

    def test_facts_are_on_both_flyer_and_web_page(self):
        page = words(PAGE)
        # What backs up the flyer's headline.
        for support in (
                "Your GED® can open the door to a better job or college.",
                "Many employers, community colleges and universities accept a GED in place of a "
                "high school diploma.",
                "If you left school without a diploma, a GED gives you another way forward."):
            with self.subTest(support=support):
                self.assertIn(squash(support), page)
        for fact in (
                "Portland Community College can help you get ready for the test, in person or online.",
                "Build your skills in reading, writing, math, social studies and science.",
                "Take classes in person or online.",
                "You may qualify for a class fee waiver. Free practice tests and free "
                "official GED tests may also be available.",
                "apply for a scholarship of up to $1,500 toward PCC credit classes.",
                "Eligibility rules apply",
                "Call PCC", PHONE,
                "GED® is a registered trademark of the American Council on Education."):
            with self.subTest(fact=fact):
                self.assertIn(squash(fact), self.text)
                self.assertIn(squash(fact), page)

    def test_every_number_is_on_the_web_page(self):
        page = words(PAGE)
        text = self.pdf["text"].replace(URL, "")
        for number in re.findall(r"\$?\d[\d,.-]*\d", text):
            with self.subTest(number=number):
                self.assertIn(number, page)

    def test_spec_colors_are_in_the_pdf(self):
        used = {tuple(round(float(n) * 255) for n in match)
                for match in re.findall(rb"([\d.]+) ([\d.]+) ([\d.]+) rg\b", self.streams)}
        for name, color in (("turquoise", (0, 142, 170)), ("white", (250, 250, 250)),
                            ("navy", (0, 56, 101)), ("gray", (89, 89, 89))):
            with self.subTest(color=name):
                self.assertIn(color, used)

    def test_says_it_is_a_student_project(self):
        self.has("Student class project. Not an official Portland Community College flyer.")

    def test_no_picture_files(self):
        # A logo would normally be a picture file. The two drawings are checked by eye.
        self.assertNotIn(b"/Subtype /Image", self.raw)
        self.assertIsNone(re.search(r"<img|<image|url\((?!#)|data:", self.source))
        self.assertEqual(len(re.findall(r"<svg", self.source)), 2)

    def test_no_computer_username_or_folder_path(self):
        everything = self.raw + self.streams + self.source.encode() + self.pdf["details"].encode()
        self.assertNotIn(getpass.getuser().encode(), everything)
        self.assertNotIn(b"/Users/", everything)
        self.assertNotIn(b"file://", everything)


if __name__ == "__main__":
    unittest.main()
