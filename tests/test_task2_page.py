# Checks Task 2: "Check the page's links, look, and phone layout".
# How to run it, from the project folder (needs the internet and Google Chrome):
#   python3 -B -m unittest discover -s tests -v
#
# These tests only read. They open index.html from this computer in a hidden
# Chrome window with a temporary profile, and open the page's web links with curl.
# They do not call, email, or submit anything.
#
# They do NOT prove that the Bureau of Labor Statistics (BLS) link opens the
# right page, because that website refuses automated requests. A person has to
# click it. They also cannot judge how the page looks, or recognize a logo drawn
# by hand, so a person or agent still has to look at pictures of the page.
#
# Updated January 1, 2027: the user decided to add a "Call PCC" box near the top
# and keep PCC's four steps. Step 1 is still "Apply to PCC", so the box must not
# call itself a step.
#
# Updated again January 1, 2027: the user chose three design changes. A turquoise
# path joins step circles 1 to 4, a "See the four steps" link sits under the top
# button and the March 17 deadline stands out, and the phone and email are larger
# and repeated near the last button.

import html
import json
import os
import pathlib
import re
import subprocess
import tempfile
import time
import unittest

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(PROJECT, "index.html")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

GED = "https://www.pcc.edu/ged/"
BLS = "https://www.bls.gov/careeroutlook/2026/data-on-display/education-pays.htm"

# Each web link that curl can open, and words its page title must have.
LINKS = {
    GED: "GED Test Prep at PCC",
    "https://www.pcc.edu/ged/pcc-ged-completer-scholarship/": "GED Completer scholarship",
    "https://connect.pcc.edu/portal/app_login": "Panther Portal",
    "https://www.pcc.edu/testing/casas-placement-testing/": "CASAS placement testing",
}
SPEC_COLORS = {"--turquoise": "#008EAA", "--white": "#FAFAFA",
               "--navy": "#003865", "--gray": "#595959"}

# Runs inside the page. Returns sizes, and every piece of text with its place,
# size, colors and the block it belongs to.
MEASURE = r"""
(() => {
  const canvas = document.createElement('canvas').getContext('2d', {willReadFrequently: true});
  const rgba = c => { canvas.clearRect(0, 0, 1, 1); canvas.fillStyle = c;
    canvas.fillRect(0, 0, 1, 1); return [...canvas.getImageData(0, 0, 1, 1).data]; };
  const behind = e => { for (; e; e = e.parentElement) {
    const c = rgba(getComputedStyle(e).backgroundColor); if (c[3]) return c; }
    return [255, 255, 255, 255]; };
  const block = e => { while (getComputedStyle(e).display === 'inline') e = e.parentElement; return e; };
  const blocks = [], text = [];
  const add = (words, e, style, rects, back) => {
    const b = block(e); if (!blocks.includes(b)) blocks.push(b);
    text.push({words, block: blocks.indexOf(b), size: parseFloat(style.fontSize),
      bold: parseInt(style.fontWeight) >= 700, color: rgba(style.color), back,
      visible: style.visibility === 'visible' && style.opacity === '1',
      rects: rects.map(r => [r.left, r.top + scrollY, r.right, r.bottom + scrollY])});
  };
  const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walk.nextNode()) {
    const n = walk.currentNode, e = n.parentElement;
    if (!n.data.trim() || e.closest('svg, style, script')) continue;
    const range = document.createRange(); range.selectNodeContents(n);
    add(n.data.trim(), e, getComputedStyle(e), [...range.getClientRects()], behind(e));
  }
  document.querySelectorAll('.steps li').forEach(li => {
    const s = getComputedStyle(li, '::before'), r = li.getBoundingClientRect();
    add('step number', li, s, [{left: r.left, top: r.top, right: r.left + parseFloat(s.width),
      bottom: r.top + parseFloat(s.height)}], rgba(s.backgroundColor));
  });
  const boxes = [...document.body.querySelectorAll('*')].filter(e => !e.closest('defs, clipPath')
    && !(e.closest('svg') && e.tagName !== 'svg'));
  const outside = boxes.filter(e => { const r = e.getBoundingClientRect();
    return r.left < -0.5 || r.right > innerWidth + 0.5; }).map(e => e.outerHTML.slice(0, 60));
  const cut = boxes.filter(e => e.tagName !== 'svg' && getComputedStyle(e).overflow !== 'visible'
    && (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1))
    .map(e => e.outerHTML.slice(0, 60));
  scrollTo({left: 500, top: 0, behavior: 'instant'}); const moved = scrollX;
  scrollTo({left: 0, top: 0, behavior: 'instant'});
  return {inner: innerWidth, content: document.documentElement.scrollWidth,
    height: document.documentElement.scrollHeight, moved, outside, cut, text};
})()
"""


class Browser:
    """A hidden Chrome window, controlled through two pipes (no network port)."""

    def __init__(self):
        self.folder = tempfile.TemporaryDirectory()
        to_read, self.to_chrome = os.pipe()
        self.from_chrome, to_write = os.pipe()
        start = 'exec "$@" 3<&%d 4>&%d' % (to_read, to_write)
        self.process = subprocess.Popen(
            ["/bin/bash", "-c", start, "chrome", CHROME, "--headless=new",
             "--remote-debugging-pipe", "--user-data-dir=" + self.folder.name,
             "--no-first-run", "--disable-extensions", "--hide-scrollbars", "about:blank"],
            pass_fds=(to_read, to_write), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        os.close(to_read)
        os.close(to_write)
        self.buffer, self.number, self.events, self.session = b"", 0, [], None
        target = self.send("Target.createTarget", url="about:blank")["targetId"]
        self.session = self.send("Target.attachToTarget", targetId=target, flatten=True)["sessionId"]
        for area in ("Page", "Network", "DOM", "CSS"):
            self.send(area + ".enable")

    def message(self):
        while b"\0" not in self.buffer:
            data = os.read(self.from_chrome, 1 << 20)
            if not data:
                raise RuntimeError("Chrome closed")
            self.buffer += data
        one, self.buffer = self.buffer.split(b"\0", 1)
        return json.loads(one)

    def send(self, method, **params):
        self.number += 1
        call = {"id": self.number, "method": method, "params": params}
        if self.session:
            call["sessionId"] = self.session
        os.write(self.to_chrome, json.dumps(call).encode() + b"\0")
        while True:
            answer = self.message()
            if answer.get("id") == self.number:
                if "error" in answer:
                    raise RuntimeError(answer["error"])
                return answer["result"]
            self.events.append(answer)

    def open(self, width):
        self.send("Emulation.setDeviceMetricsOverride", width=width, height=812,
                  deviceScaleFactor=1, mobile=width < 700)
        self.events = []
        self.send("Page.navigate", url=pathlib.Path(PAGE).as_uri())
        while not any(e.get("method") == "Page.loadEventFired" for e in self.events):
            self.events.append(self.message())

    def run(self, code):
        answer = self.send("Runtime.evaluate", expression=code, returnByValue=True)
        if "exceptionDetails" in answer:
            raise RuntimeError(answer["exceptionDetails"])
        return answer["result"].get("value")

    def close(self):
        try:
            self.session = None
            self.send("Browser.close")
        except (RuntimeError, OSError):
            pass
        self.process.wait(timeout=30)
        os.close(self.to_chrome)
        os.close(self.from_chrome)
        self.folder.cleanup()


def contrast(one, two):
    def light(color):
        parts = [c / 255 for c in color[:3]]
        parts = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in parts]
        return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]
    high, low = sorted((light(one), light(two)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def needed(item):
    """Large text (24px, or 18.66px bold) needs 3 to 1. Other text needs 4.5 to 1."""
    large = item["size"] >= 24 or (item["bold"] and item["size"] >= 18.66)
    return 3 if large else 4.5


def overlaps(text):
    found = []
    for i, a in enumerate(text):
        for b in text[i + 1:]:
            if a["block"] != b["block"] and any(
                    min(p[2], q[2]) - max(p[0], q[0]) > 1 and min(p[3], q[3]) - max(p[1], q[1]) > 1
                    for p in a["rects"] for q in b["rects"]):
                found.append((a["words"][:40], b["words"][:40]))
    return found


class Code(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(PAGE, encoding="utf-8") as f:
            cls.code = re.sub(r"(?s)<!--.*?-->", "", f.read())
        cls.body = cls.code.split("<body>", 1)[1]
        cls.words = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", cls.body)).split())
        cls.links = re.findall(r'<a\b[^>]*\bhref="([^"]+)"', cls.body)

    def section(self, name):
        return re.search(r'(?s)<section class="%s">.*?</section>' % name, self.body).group()

    # The five page parts
    def test_headline_and_pitch(self):
        self.assertEqual(len(re.findall(r"<h1\b", self.body)), 1)
        header = re.search(r"(?s)<header>.*?</header>", self.body).group()
        headline = re.search(r"(?s)<h1>(.*?)</h1>\s*<p>.+?</p>", header).group(1)
        for word in ("GED", "better job", "college"):
            self.assertIn(word, headline)

    def test_call_box_is_near_the_top_and_not_a_step(self):
        header = re.search(r"(?s)<header>.*?</header>", self.body).group()
        box = '<a class="call" href="tel:+19717226255">Ready to start? Call PCC <b>971-722-6255</b></a>'
        self.assertEqual(self.body.count('class="call"'), 1)
        self.assertRegex(header, r"(?s)</h1>\s*<p>[^<]+</p>\s*" + re.escape(box) + r'\s*<a class="button"')
        self.assertNotRegex(header, r"(?i)first step|\bstep (1|one)\b")

    def test_steps_are_still_pccs_steps_in_order(self):
        self.assertEqual(re.findall(r"<li><h3>([^<]+)</h3>", self.section("steps")),
                         ["Apply to PCC", "Take the placement tests", "Go to an intake session",
                          "Register and pay"])

    def test_what_pcc_offers_with_ways_to_lower_the_cost(self):
        offer = self.section("offer")
        self.assertIn("<h2>What PCC offers</h2>", offer)
        self.assertRegex(offer, r"Help with costs</h3><p>[^<]*fee waiver")

    def test_four_steps(self):
        steps = re.search(r"(?s)<ol>.*?</ol>", self.section("steps")).group()
        self.assertEqual(len(re.findall(r"<li><h3>[^<]+</h3><p>.+?</p></li>", steps)), 4)

    def test_button_to_pcc_ged_page(self):
        buttons = re.findall(r'<a class="button" href="([^"]+)">([^<]+)</a>', self.body)
        self.assertTrue(buttons)
        for address, label in buttons:
            self.assertEqual(address, GED)
            self.assertIn("PCC's GED page", label)

    def test_three_cost_questions_with_answers(self):
        pairs = re.findall(r"(?s)<dt>([^<]+\?)</dt><dd>(.+?)</dd>", self.section("questions"))
        self.assertEqual(len(pairs), 3)
        for question, _ in pairs:
            self.assertRegex(question, r"cost|fee")

    # Links
    def test_every_web_link_is_one_we_check(self):
        web = {a for a in self.links if not a.startswith(("tel:", "mailto:", "#"))}
        self.assertEqual(web, set(LINKS) | {BLS})

    def test_links_inside_the_page_point_to_a_real_place(self):
        inside = [a for a in self.links if a.startswith("#")]
        self.assertEqual(inside, ["#steps"])
        ids = re.findall(r'\bid="([^"]+)"', self.body)
        for address in inside:
            self.assertEqual(ids.count(address[1:]), 1, address)
        self.assertIn('<h2 id="steps">How to get started</h2>', self.section("steps"))

    def test_jump_link_is_under_the_top_button(self):
        header = re.search(r"(?s)<header>.*?</header>", self.body).group()
        self.assertRegex(header, r'<a class="button"[^>]*>[^<]+</a>\s*'
                                 r'<a class="jump" href="#steps">See the four steps</a>')

    def test_contact_details_follow_the_last_button(self):
        self.assertRegex(self.section("last"), r'(?s)<a class="button".*?</a>\s*<p class="contact">[^<]*'
                         r'<a href="tel:\+19717226255">971-722-6255</a> or email '
                         r'<a href="mailto:ged-group@pcc\.edu">ged-group@pcc\.edu</a>\.</p>')

    def test_web_links_open_the_right_page(self):
        for address, title in LINKS.items():
            with self.subTest(address):
                result = subprocess.run(
                    ["curl", "-q", "-sS", "-L", "--max-time", "40", "-w", "\n%{http_code}", address],
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
                page, status = result.stdout.decode("utf-8", "replace").rsplit("\n", 1)
                self.assertEqual(status, "200")
                found = re.search(r"(?is)<title[^>]*>(.*?)</title>", page).group(1)
                found = html.unescape(found).replace("\u00ae", "")  # drop the registered sign
                self.assertIn(title.lower(), found.lower())

    def test_phone_and_email_links_match_pcc(self):
        self.assertIn('<a href="tel:+19717226255">971-722-6255</a>', self.body)
        self.assertIn('<a href="mailto:ged-group@pcc.edu">ged-group@pcc.edu</a>', self.body)
        # The box near the top, the "Questions?" line, then the last section. No others.
        self.assertEqual([a for a in self.links if a.startswith(("tel:", "mailto:"))],
                         ["tel:+19717226255", "tel:+19717226255", "mailto:ged-group@pcc.edu",
                          "tel:+19717226255", "mailto:ged-group@pcc.edu"])
        page = subprocess.run(["curl", "-q", "-sS", "-L", "--max-time", "40", GED],
                              stdout=subprocess.PIPE, timeout=60).stdout.decode("utf-8", "replace")
        self.assertIn("971-722-6255", page)
        self.assertIn("mailto:ged-group@pcc.edu", page)

    # Colors, one file, student project, no logo, no form
    def test_main_colors_match_spec(self):
        for name, value in SPEC_COLORS.items():
            self.assertRegex(self.code, r"(?i)%s:\s*%s;" % (name, value))
        rules = self.code.split("</style>")[0].split("}", 1)[1]
        self.assertEqual(re.findall(r"#[0-9a-fA-F]{3,8}\b", rules), [])

    def test_css_is_inside_the_file(self):
        self.assertEqual(len(re.findall(r"<style\b", self.code)), 1)
        self.assertNotRegex(self.code, r"(?i)<link\b|<script\b|<iframe\b|@import|\burl\((?!#)")

    def test_says_student_project_at_top_and_bottom(self):
        note = "Student class project. Not an official Portland Community College page."
        self.assertTrue(self.words.startswith(note))
        self.assertIn(note, re.search(r"(?s)<footer>.*?</footer>", self.body).group())

    def test_no_image_files_and_no_form(self):
        self.assertNotRegex(self.code, r"(?i)<(img|image|picture|object|embed|video|canvas)\b|data:image")
        self.assertNotRegex(self.code, r"(?i)<(form|input|textarea|select|button)\b|contenteditable")
        self.assertEqual(len(re.findall(r"<svg\b", self.code)), 1)


class Layout(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.browser = Browser()
        cls.addClassCleanup(cls.browser.close)

    def check(self, width, extra=""):
        self.browser.open(width)
        if extra:
            self.browser.run("document.head.insertAdjacentHTML('beforeend', '<style>%s</style>')" % extra)
        seen = self.browser.run(MEASURE)
        self.assertEqual(seen["inner"], width)
        self.assertLessEqual(seen["content"], width)
        self.assertEqual(seen["moved"], 0)
        self.assertEqual(seen["outside"], [])
        self.assertEqual(seen["cut"], [])
        self.assertGreater(len(seen["text"]), 40)
        for item in seen["text"]:
            self.assertTrue(item["visible"] and item["rects"], item["words"])
            self.assertGreaterEqual(item["size"], 15, item["words"])
            for left, _, right, _ in item["rects"]:
                self.assertGreaterEqual(left, 0, item["words"])
                self.assertLessEqual(right, width, item["words"])
        self.assertEqual(overlaps(seen["text"]), [])
        return seen

    def test_phone_375(self):
        self.check(375)

    def test_phone_375_when_nothing_hides_sideways_overflow(self):
        self.check(375, "body { overflow-x: visible !important }")

    def test_phone_375_in_arial(self):
        # Many phones do not have Trebuchet MS, the first font in the list.
        self.check(375, "* { font-family: Arial, sans-serif !important }")

    def test_other_widths(self):
        for width in (320, 414, 521, 680, 681, 768, 900, 901, 1280):
            with self.subTest(width):
                self.check(width)

    def test_text_contrast(self):
        for width in (375, 1280):
            self.browser.open(width)
            for item in self.browser.run(MEASURE)["text"]:
                with self.subTest(width=width, words=item["words"][:40]):
                    self.assertGreaterEqual(contrast(item["color"], item["back"]), needed(item))

    def test_button_contrast_under_the_mouse(self):
        self.browser.open(1280)
        root = self.browser.send("DOM.getDocument")["root"]["nodeId"]
        nodes = self.browser.send("DOM.querySelectorAll", nodeId=root, selector=".button")["nodeIds"]
        self.assertEqual(len(nodes), 2)
        before = self.browser.run("getComputedStyle(document.querySelector('.button')).color")
        for node in nodes:
            self.browser.send("CSS.forcePseudoState", nodeId=node, forcedPseudoClasses=["hover"])
        after = self.browser.run("getComputedStyle(document.querySelector('.button')).color")
        self.assertNotEqual(before, after)
        for item in self.browser.run(MEASURE)["text"]:
            if item["words"] == "Visit PCC's GED page":
                self.assertGreaterEqual(contrast(item["color"], item["back"]), needed(item))

    def test_call_box_number_is_on_one_line_and_easy_to_tap(self):
        for width in (320, 375, 414, 680, 681, 768, 1280):
            for font in ("", "* { font-family: Arial, sans-serif !important }"):
                with self.subTest(width=width, font=font):
                    self.browser.open(width)
                    if font:
                        self.browser.run("document.head.insertAdjacentHTML('beforeend', '<style>%s</style>')" % font)
                    lines, left, right, box_left, box_right, height = self.browser.run("""(() => {
                        const box = document.querySelector('.call'), range = document.createRange();
                        range.selectNodeContents(box.querySelector('b'));
                        const n = range.getBoundingClientRect(), b = box.getBoundingClientRect();
                        return [range.getClientRects().length, n.left, n.right, b.left, b.right, b.height];
                    })()""")
                    self.assertEqual(lines, 1)
                    self.assertGreaterEqual(left, box_left)
                    self.assertLessEqual(right, box_right)
                    self.assertGreaterEqual(height, 44)  # a comfortable size for a finger

    def test_call_box_contrast_under_the_mouse_and_with_focus(self):
        self.browser.open(1280)
        root = self.browser.send("DOM.getDocument")["root"]["nodeId"]
        node = self.browser.send("DOM.querySelector", nodeId=root, selector=".call")["nodeId"]
        colors = """(() => { const s = getComputedStyle(document.querySelector('.call')),
            h = getComputedStyle(document.querySelector('header')),
            list = c => c.match(/[\\d.]+/g).map(Number);
            return [list(s.color), list(s.backgroundColor), list(s.outlineColor),
                    list(h.backgroundColor), s.outlineStyle, parseFloat(s.outlineWidth)]; })()"""
        before = self.browser.run(colors)
        self.browser.send("CSS.forcePseudoState", nodeId=node, forcedPseudoClasses=["hover"])
        after = self.browser.run(colors)
        self.assertNotEqual(before[:2], after[:2])
        self.assertGreaterEqual(contrast(after[0], after[1]), 4.5)
        self.browser.send("CSS.forcePseudoState", nodeId=node, forcedPseudoClasses=["focus", "focus-visible"])
        focus = self.browser.run(colors)
        self.assertEqual(focus[4], "solid")
        self.assertGreaterEqual(focus[5], 2)
        self.assertGreaterEqual(contrast(focus[2], focus[3]), 3)  # an outline needs 3 to 1

    # The three design changes
    def each_layout(self):
        for width in (320, 375, 768, 900, 901, 1280):
            for font in ("", "* { font-family: Arial, sans-serif !important }"):
                self.browser.open(width)
                if font:
                    self.browser.run("document.head.insertAdjacentHTML('beforeend', '<style>%s</style>')" % font)
                yield width, font

    def test_path_joins_the_step_circles_and_stops_at_step_4(self):
        for width, font in self.each_layout():
            with self.subTest(width=width, font=font):
                steps = self.browser.run("""[...document.querySelectorAll('.steps li')].map(li => {
                    const r = li.getBoundingClientRect(), c = getComputedStyle(li, '::before'),
                      a = getComputedStyle(li, '::after'), n = parseFloat;
                    return {content: a.content, color: a.backgroundColor, circleColor: c.backgroundColor,
                      shown: a.display !== 'none' && a.visibility === 'visible' && a.opacity === '1',
                      circle: [r.left, r.top, r.left + n(c.width), r.top + n(c.height)],
                      path: [r.left + n(a.left), r.top + n(a.top), r.left + n(a.left) + n(a.width),
                             r.top + n(a.top) + n(a.height)]}; })""")
                text = self.browser.run("""(() => { const all = [],
                    walk = document.createTreeWalker(document.querySelector('.steps'), NodeFilter.SHOW_TEXT);
                    while (walk.nextNode()) { if (!walk.currentNode.data.trim()) continue;
                      const g = document.createRange(); g.selectNodeContents(walk.currentNode);
                      for (const r of g.getClientRects()) all.push([r.left, r.top, r.right, r.bottom]); }
                    return all; })()""")
                self.assertEqual(len(steps), 4)
                self.assertGreater(len(text), 10)
                self.assertEqual(steps[3]["content"], "none")
                along, across = (1, 0) if width <= 900 else (0, 1)  # down, or sideways
                for one, two in zip(steps, steps[1:]):
                    path = one["path"]
                    self.assertTrue(one["shown"] and one["content"] != "none")
                    self.assertEqual(one["color"], one["circleColor"])
                    self.assertAlmostEqual(path[along], one["circle"][along + 2], delta=1)
                    self.assertAlmostEqual(path[along + 2], two["circle"][along], delta=1)
                    self.assertGreater(path[along + 2] - path[along], 10)
                    self.assertGreaterEqual(path[across + 2] - path[across], 4)
                    for circle in (one["circle"], two["circle"]):
                        self.assertAlmostEqual((path[across] + path[across + 2]) / 2,
                                               (circle[across] + circle[across + 2]) / 2, delta=1)
                    for r in text:
                        self.assertFalse(min(r[2], path[2]) > max(r[0], path[0])
                                         and min(r[3], path[3]) > max(r[1], path[1]), (r, path))

    def test_jump_and_contact_links_are_large_and_easy_to_tap(self):
        for width, font in self.each_layout():
            with self.subTest(width=width, font=font):
                links = self.browser.run("""[...document.querySelectorAll('.jump, .contact a')].map(a => {
                    const r = a.getBoundingClientRect();
                    return {words: a.textContent, lines: a.getClientRects().length, size: parseFloat(getComputedStyle(a).fontSize),
                      box: [r.left, r.top, r.right, r.bottom], jump: a.className === 'jump'}; })""")
                self.assertEqual(len(links), 5)
                for i, link in enumerate(links):
                    left, top, right, bottom = link["box"]
                    self.assertEqual(link["lines"], 1, link["words"])
                    self.assertGreaterEqual(bottom - top, 44, link["words"])
                    self.assertGreaterEqual(right - left, 44, link["words"])
                    self.assertGreaterEqual(link["size"], 20 if link["jump"] else 24)
                    for other in links[i + 1:]:  # a finger must not hit two links at once
                        o = other["box"]
                        self.assertFalse(min(right, o[2]) - max(left, o[0]) > 1
                                         and min(bottom, o[3]) - max(top, o[1]) > 1, (link, other))

    def test_jump_link_shows_the_steps_heading(self):
        self.browser.send("Emulation.setEmulatedMedia",
                          features=[{"name": "prefers-reduced-motion", "value": "reduce"}])
        try:
            for width in (375, 768, 1280):
                with self.subTest(width):
                    self.browser.open(width)
                    self.browser.run("document.querySelector('.jump').click()")
                    for _ in range(50):
                        if self.browser.run("scrollY") > 0:
                            break
                        time.sleep(0.05)
                    top = self.browser.run("document.getElementById('steps').getBoundingClientRect().top")
                    self.assertGreaterEqual(top, 0)
                    self.assertLessEqual(top, 100)
        finally:
            self.browser.send("Emulation.setEmulatedMedia", features=[])

    def test_deadline_stands_out(self):
        for width, font in self.each_layout():
            with self.subTest(width=width, font=font):
                words, weight, color, around, top, before = self.browser.run("""(() => {
                    const d = document.querySelector('.steps li strong'), s = getComputedStyle(d);
                    return [d.textContent, parseInt(s.fontWeight), s.color, getComputedStyle(d.parentElement).color,
                      d.getBoundingClientRect().top, d.parentElement.querySelector('a').getBoundingClientRect().bottom];
                    })()""")
                self.assertEqual(words, "Spring term applications must be in by March 17.")
                self.assertGreaterEqual(weight, 700)
                self.assertNotEqual(color, around)
                self.assertGreaterEqual(top, before)  # on its own line

    def test_new_links_show_a_clear_focus_outline(self):
        self.browser.open(1280)
        root = self.browser.send("DOM.getDocument")["root"]["nodeId"]
        nodes = self.browser.send("DOM.querySelectorAll", nodeId=root, selector=".jump, .contact a")["nodeIds"]
        self.assertEqual(len(nodes), 5)
        for node in nodes:
            self.browser.send("CSS.forcePseudoState", nodeId=node, forcedPseudoClasses=["focus", "focus-visible"])
        for style, size, line, back in self.browser.run("""[...document.querySelectorAll('.jump, .contact a')].map(a => {
                const s = getComputedStyle(a), list = c => c.match(/[\\d.]+/g).map(Number);
                let e = a; while (/, 0\\)$/.test(getComputedStyle(e).backgroundColor)) e = e.parentElement;
                return [s.outlineStyle, parseFloat(s.outlineWidth), list(s.outlineColor),
                        list(getComputedStyle(e).backgroundColor)]; })"""):
            self.assertEqual(style, "solid")
            self.assertGreaterEqual(size, 2)
            self.assertGreaterEqual(contrast(line, back), 3)

    def test_page_loads_only_itself(self):
        self.browser.open(375)
        asked = [e["params"]["request"]["url"] for e in self.browser.events
                 if e.get("method") == "Network.requestWillBeSent"]
        self.assertEqual(asked, [pathlib.Path(PAGE).as_uri()])


if __name__ == "__main__":
    unittest.main()
