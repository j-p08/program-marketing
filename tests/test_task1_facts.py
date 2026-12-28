# Checks Task 1: "Check every fact on the page".
# How to run it, from the project folder (needs the internet):
#   python3 -B -m unittest discover -s tests -v
#
# These tests only read. They open PCC's and GED.com's public pages and compare
# them with index.html and the Task 1 part of work/build-notes.md.
#
# They do NOT check the pay figures against the Bureau of Labor Statistics,
# because that website refuses automated requests. A person has to do that.
#
# They look for set words, so a person still has to read the whole page to be
# sure that nothing was missed. If a source test fails later, PCC or GED.com may
# have changed its page. Compare it with index.html before changing this file.

import html
import os
import re
import subprocess
import unittest

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(PROJECT, "index.html")
NOTES = os.path.join(PROJECT, "work", "build-notes.md")

GED = "https://www.pcc.edu/ged/"
ONLINE = "https://www.pcc.edu/ged/online/"
SCHOLARSHIP = "https://www.pcc.edu/ged/pcc-ged-completer-scholarship/"
CASAS = "https://www.pcc.edu/testing/casas-placement-testing/"
TESTING = "https://www.pcc.edu/testing/high-school-equivalency/"
OREGON = "https://www.ged.com/policies/oregon.html"
APPLY = "https://connect.pcc.edu/portal/app_login"


def words(source):
    """The words a visitor sees, without tags or the registered sign."""
    source = re.sub(r"(?s)<!--.*?-->|<(script|style|svg)\b.*?</\1>", " ", source)
    text = html.unescape(re.sub(r"<[^>]+>", " ", source))
    text = text.replace("\u00ae", "").replace("\u2019", "'").replace("\u200c", "")
    return re.sub(r"\s+([.,])", r"\1", " ".join(text.split()))


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class Facts(unittest.TestCase):
    pages = {}

    @classmethod
    def setUpClass(cls):
        cls.code = read(PAGE)
        cls.page = words(cls.code)
        section = re.search(r"(?ms)^## Task 1:.*?(?=^## |\Z)", read(NOTES)).group()
        cls.section = section
        table = section.split("### Fact sources", 1)[1].split("\n### ", 1)[0]
        cls.rows = [r for r in table.splitlines() if r.startswith("|")][2:]

    def source(self, url):
        if url not in self.pages:
            got = subprocess.run(["curl", "-fsSL", "-m", "40", url], capture_output=True)
            self.assertEqual(got.returncode, 0, url + " " + got.stderr.decode())
            self.pages[url] = got.stdout.decode("utf-8", "replace")
        return self.pages[url]

    def check(self, on_page, url, on_source):
        for phrase in on_page:
            with self.subTest(on_the_page=phrase):
                self.assertIn(phrase, self.page)
        text = words(self.source(url))
        for phrase in on_source:
            with self.subTest(source=url, phrase=phrase):
                self.assertTrue(phrase in text, "Not found on the source page")

    # The page against its sources

    def test_class_prices(self):
        self.check(["$37 to $158", "$60 to $190 per term"], GED,
                   ["$37 to $158", "$60 to $190 per term", "purchase of a textbook"])

    def test_fee_waiver(self):
        self.check(["You may qualify for a class fee waiver", "apply again each term"], GED,
                   ["You may qualify for a class fee waiver", "each term they enroll"])

    def test_free_tests(self):
        self.check(["Free practice tests and free official GED tests may also be available"],
                   ONLINE, ["Free GED Ready practice tests", "Free GED official tests",
                            "instructor can provide more info about eligibility"])

    def test_scholarship(self):
        self.check(["scholarship of up to $1,500 toward PCC credit classes"], SCHOLARSHIP,
                   ["up to $1,500 over two terms", "credit classes", "Up to 16 scholarships"])

    def test_steps(self):
        self.check(["must be in by March 17", "CASAS reading and math tests",
                    "need a Windows computer", "Adult Ed Navigator"], GED,
                   ["must be submitted by March 17", "CASAS reading and math tests",
                    "need a Windows computer", "Adult Ed Navigator",
                    "pay for your classes at the time of registration"])

    def test_campus_testing(self):
        self.check(["on campus"], CASAS, ["Cascade", "Math and Reading"])

    def test_classes_and_who_accepts_a_ged(self):
        self.check(["reading, writing, math, social studies and science",
                    "in person or online", "accept a GED in place of a high school diploma"], GED,
                   ["math, reading and writing, social studies, and science",
                    "Classes are held in-person and online",
                    "accepted as a substitute for a high school diploma by many employers"])

    def test_phone_and_email(self):
        self.check(["971-722-6255", "ged-group@pcc.edu"], GED,
                   ["971-722-6255", "ged-group@pcc.edu"])
        self.assertIn('href="tel:+19717226255"', self.code)
        self.assertIn('href="mailto:ged-group@pcc.edu"', self.code)

    def test_application_link_is_the_one_pcc_gives_ged_students(self):
        self.assertIn('href="%s"' % APPLY, self.code)
        self.assertIn(APPLY, self.source(GED))

    def test_ged_test_price(self):
        self.check(["$44 each, or $176 for all four"], OREGON, ["Oregon charges $44 per subject"])
        self.check([], TESTING, ["$44 per subject (there are four subjects)"])
        self.assertEqual(4 * 44, 176)

    # The build notes

    def test_every_row_has_a_source_and_a_date(self):
        self.assertTrue(self.rows)
        for row in self.rows:
            with self.subTest(row=row[:60]):
                self.assertRegex(row, r"https://")
                self.assertRegex(row, r"December \d+, 2026")

    def test_every_number_on_the_page_is_in_the_notes(self):
        numbers = re.findall(r"\$[\d,]*\d|\d{3}-\d{3}-\d{4}|March \d+|\b20\d\d\b", self.page)
        self.assertTrue(numbers)
        for number in sorted(set(numbers)):
            with self.subTest(number=number):
                self.assertRegex(self.section, re.escape(number) + r"(?!\d)")

    def test_notes_say_the_placement_tests_show_which_classes_fit(self):
        # On the page: "The CASAS reading and math tests show which classes fit you."
        self.assertIn("show which classes fit you", self.page)
        rows = re.sub(r"https?://\S+", "", "\n".join(self.rows))
        self.assertRegex(rows, r"(?i)which class|classes fit|fit you|placement|recommended")


if __name__ == "__main__":
    unittest.main()
