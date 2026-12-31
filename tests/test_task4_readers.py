# Checks Task 4: "Ask three people to read the page".
# How to run it, from the project folder (needs no internet):
#   python3 -B -m unittest discover -s tests -v
#
# These tests only read files. They do not contact anyone.
#
# They cannot prove who sent the message, that three people read the page, or
# that their answers were right. Only the user knows that. They also cannot
# recognize a person's name in a sentence, so a person has to read for that.

import os
import re
import unittest

URL = "https://j-p08.github.io/program-marketing/"
PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(PROJECT, "reader-questions.md")

# Fonts that came with the canvas-design skill. Their license files name the
# font designers, so the privacy check skips this one folder.
FONTS = os.path.join(PROJECT, ".claude", "skills", "canvas-design", "canvas-fonts")

# The log of terminal commands. It stays on this computer because .gitignore
# lists it, so the privacy check skips this one file.
COMMAND_LOG = os.path.join(PROJECT, "work", "command-log.md")

# PCC's public contact details, which are allowed in the project.
PCC_EMAIL = "ged-group@pcc.edu"
PCC_PHONE = "9717226255"

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<!\d)(?:\+?1[-. ]?)?\(?\d{3}\)?[-. ]?\d{3}[-. ]?\d{4}(?!\d)")


def read(path):
    with open(path, encoding="utf-8") as file:
        return file.read()


def project_text_files():
    for folder, subfolders, names in os.walk(PROJECT):
        subfolders[:] = [s for s in subfolders if s not in (".git", "__pycache__")
                         and os.path.join(folder, s) != FONTS]
        for name in names:
            path = os.path.join(folder, name)
            if name.endswith((".md", ".html", ".py", ".txt")) and path != COMMAND_LOG:
                yield path


class Message(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = read(FILE)
        cls.boxes = re.findall(r"```text\n(.*?)\n```", cls.text, re.S)
        cls.message = cls.boxes[0] if cls.boxes else ""

    def test_one_short_message(self):
        self.assertEqual(len(self.boxes), 1)
        self.assertTrue(0 < len(self.message.split()) <= 150)

    def test_web_address_is_there_once_and_is_the_only_link(self):
        self.assertEqual(re.findall(r"https?://\S+", self.message), [URL])

    def test_exactly_the_two_questions(self):
        numbered = re.findall(r"^\d+\. (.+)$", self.message, re.M)
        self.assertEqual(numbered, ["What does PCC offer?", "What would you do first?"])

    def test_does_not_give_the_answers_away(self):
        words = self.message.replace(URL, "")
        for hint in (r"\bGED", r"\bappl(y|ication)", r"\bdiploma", r"\btests?\b",
                     r"\bprep", r"\bclass(es)\b", r"\bget ready", r"\bintake",
                     r"\bscholarship", r"\bwaiver", r"\bplacement", r"\bregister"):
            self.assertIsNone(re.search(hint, words, re.I), hint)

    def test_answers_come_after_the_message_and_are_marked_do_not_send(self):
        marker = self.text.index("DO NOT SEND")
        self.assertGreater(marker, self.text.index(self.message))
        self.assertGreater(self.text.index("What counts as correct"), marker)


class ResultsAndPrivacy(unittest.TestCase):
    def test_three_numbered_readers_with_both_results(self):
        rows = [[cell.strip() for cell in line.strip().strip("|").split("|")]
                for line in read(FILE).splitlines() if line.startswith("| Reader ")]
        rows = [row for row in rows if row[0] != "Reader"]
        self.assertEqual([row[0] for row in rows], ["Reader 1", "Reader 2", "Reader 3"])
        for row in rows:
            self.assertEqual(len(row), 4)
            self.assertRegex(row[1], r"^Yes\b")
            self.assertRegex(row[2], r"^Yes\b")

    def test_no_email_or_phone_except_pccs_own(self):
        for path in project_text_files():
            text = read(path)
            for email in EMAIL.findall(text):
                self.assertEqual(email.lower(), PCC_EMAIL, path)
            for phone in PHONE.findall(text):
                self.assertEqual(re.sub(r"\D", "", phone)[-10:], PCC_PHONE, path)


if __name__ == "__main__":
    unittest.main()
