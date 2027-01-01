# Checks Task 3: "Put the page online".
# How to run it, from the project folder (needs internet, curl, git and Google Chrome):
#   python3 -B -m unittest discover -s tests -v
#
# These tests only read. They do not change the project or anything on GitHub.
#
# APPROVED_VERSION is the commit that passed Task 2. If a later task changes the
# page and the user approves the new version, update this value to that commit.

import os
import shutil
import subprocess
import tempfile
import unittest
from html.parser import HTMLParser

URL = "https://j-p08.github.io/program-marketing/"
APPROVED_VERSION = "b494f4c"
PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def run(*command):
    return subprocess.run(command, cwd=PROJECT, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, timeout=90)


class Words(HTMLParser):
    """Collects the words a visitor can read, plus the page title."""

    def __init__(self):
        super().__init__()
        self.skip = False
        self.found = []

    def handle_starttag(self, tag, attrs):
        if tag in ("style", "script"):
            self.skip = True

    def handle_endtag(self, tag):
        if tag in ("style", "script"):
            self.skip = False

    def handle_data(self, data):
        if not self.skip:
            self.found.extend(data.split())


def words(page):
    reader = Words()
    reader.feed(page.decode("utf-8"))
    return " ".join(reader.found)


class PageIsOnline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # "-q" ignores saved curl settings, so no saved login can be used.
        result = run("curl", "-q", "-sS", "--max-time", "30",
                     "-w", "\n%{http_code} %{num_redirects} %{url_effective}", "-L", URL)
        if result.returncode != 0:
            raise RuntimeError("curl failed: " + result.stderr.decode())
        cls.page, _, info = result.stdout.rpartition(b"\n")
        cls.code, cls.redirects, cls.final = info.decode().split()

    def test_opens_without_signing_in(self):
        self.assertEqual((self.code, self.redirects, self.final), ("200", "0", URL))

    def test_same_words_as_approved_version(self):
        approved = run("git", "show", APPROVED_VERSION + ":index.html")
        self.assertEqual(approved.returncode, 0, approved.stderr.decode())
        self.assertGreater(len(words(approved.stdout)), 1000)
        self.assertEqual(words(self.page), words(approved.stdout))

    @unittest.skipUnless(os.path.exists(CHROME), "Google Chrome is not on this computer")
    def test_opens_in_private_chrome_window(self):
        # A new, empty profile has no saved logins. It is removed afterwards.
        profile = tempfile.mkdtemp()
        try:
            result = run(CHROME, "--headless=new", "--incognito", "--disable-gpu",
                         "--no-first-run", "--user-data-dir=" + profile,
                         "--dump-dom", URL)
        finally:
            shutil.rmtree(profile, ignore_errors=True)
        shown = words(result.stdout)
        self.assertIn("Your GED® can open the door to a better job or college.", shown)
        self.assertIn("Student class project. Not an official Portland Community College page.", shown)

    def test_address_is_in_build_notes(self):
        with open(os.path.join(PROJECT, "work", "build-notes.md"), encoding="utf-8") as notes:
            self.assertIn(URL, notes.read())


if __name__ == "__main__":
    unittest.main()
