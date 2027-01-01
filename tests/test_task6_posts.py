# Checks Task 6: "Write three social media posts".
# How to run it, from the project folder (needs no internet):
#   python3 -B -m unittest discover -s tests -v
#
# These tests only read. They do not open social media or post anything.
#
# They cannot prove that nothing was posted, or that a post is not a student
# story in other words. A person has to read the posts and check those.
#
# Updated January 1, 2027: the user decided the posts should tell people to call
# PCC instead of applying. PCC's own step 1 is still "Apply to PCC", so the posts
# must not label calling as a step. Later that day the user chose a new Instagram
# opening and image. A person has to look at the image; only its size is tested.
#
# Limits checked December 27, 2026 (LinkedIn and Instagram again January 1, 2027):
#   LinkedIn, 3,000: https://www.linkedin.com/help/linkedin/answer/a528176
#   Instagram, 2,200: Meta's developer page for "IG User Media" (caption)
#   Facebook, 63,206: only found in Mashable (2011) and Hootsuite's blog, not on
#   a page from Meta, so this test uses a much lower number, 2,200, to be safe.

import datetime
import getpass
import os
import re
import struct
import unittest
from html.parser import HTMLParser

URL = "https://j-p08.github.io/program-marketing/"
PHONE = "971-722-6255"  # PCC's public GED number, on https://www.pcc.edu/ged/
PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = os.path.join(PROJECT, "posts.md")
PAGE = os.path.join(PROJECT, "index.html")
IMAGE = "design/instagram-post-2.png"

# The platforms and dates the user chose, and the length limit used here.
PLAN = {
    "Facebook": (datetime.date(2027, 1, 5), 2200),
    "Instagram": (datetime.date(2027, 1, 7), 2200),
    "LinkedIn": (datetime.date(2027, 1, 12), 3000),
}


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


def tidy(text):
    return re.sub(r"\s+", " ", text)


class Posts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(POSTS, encoding="utf-8") as f:
            cls.file = f.read()
        with open(PAGE, encoding="utf-8") as f:
            reader = Words()
            reader.feed(f.read())
        cls.page = tidy("".join(reader.found))
        cls.names, cls.sections, cls.posts = [], {}, {}
        for part in re.split(r"(?m)^## ", cls.file)[1:]:
            name = re.match(r"Post \d+: (\w+)", part).group(1)
            boxes = re.findall(r"```text\n(.*?)\n```", part, re.S)
            assert len(boxes) == 1, name + " needs exactly one box"
            cls.names.append(name)
            cls.sections[name], cls.posts[name] = part, boxes[0]

    def test_exactly_three_posts_on_the_chosen_platforms(self):
        self.assertEqual(sorted(self.names), sorted(PLAN))
        self.assertEqual(self.file.count("```"), 6)

    def test_each_main_point_is_different(self):
        points = [re.search(r"\*\*Main point:\*\* (.+)", s).group(1) for s in self.sections.values()]
        self.assertEqual(len(set(points)), 3)

    def test_dates_and_weekdays(self):
        for name, (day, _) in PLAN.items():
            with self.subTest(post=name):
                expected = "{:%A}, {:%B} {}, {}".format(day, day, day.day, day.year)
                self.assertIn("**Date:** " + expected + "\n", self.sections[name])

    def test_web_address_once_and_no_other_link(self):
        for name, post in self.posts.items():
            with self.subTest(post=name):
                self.assertEqual(re.findall(r"(?:https?://|www\.)\S+", post), [URL])

    def test_length(self):
        for name, post in self.posts.items():
            with self.subTest(post=name):
                self.assertLessEqual(len(post), PLAN[name][1])
                self.assertIn("**Length:** {} characters".format(len(post)), self.sections[name])

    def test_student_note_is_near_the_top(self):
        note = "(Student class project, not an official PCC post.)"
        for name, post in self.posts.items():
            with self.subTest(post=name):
                self.assertEqual(post.split("\n\n")[1], note)

    def test_facts_are_on_the_web_page(self):
        # (post, words in the post, words on the page)
        for name, said, source in (
                ("Facebook", "can open the door to a better job or college",
                 "can open the door to a better job or college"),
                ("Facebook", "Many employers, community colleges and universities accept it in place of a high school diploma",
                 "Many employers, community colleges and universities accept a GED in place of a high school diploma"),
                ("Facebook", "can help you get ready for the test",
                 "can help you get ready for the test, in person or online"),
                ("Facebook", "reading, writing, math, social studies and science",
                 "reading, writing, math, social studies and science"),
                ("Facebook", "in person or online", "Take classes in person or online"),
                ("Instagram", "higher paying jobs", "More education often goes with higher pay."),
                ("Instagram", "access to more education",
                 "community colleges and universities accept a GED in place of a high school diploma"),
                ("Instagram", "You may qualify for a class fee waiver.", "You may qualify for a class fee waiver."),
                ("Instagram", "Ask at your intake session.", "Ask at your intake session."),
                ("Instagram", "Free practice tests and free official GED tests may also be available.",
                 "Free practice tests and free official GED tests may also be available."),
                ("Instagram", "Students who finish their GED through PCC can apply for a scholarship of up to $1,500 "
                 "toward PCC credit classes. A limited number are available each year. Eligibility rules apply.",
                 "Students who finish their GED through PCC can apply for a scholarship of up to $1,500 "
                 "toward PCC credit classes. A limited number are available each year. Eligibility rules apply."),
                ("Facebook", "call PCC at " + PHONE, "Call PCC at " + PHONE),
                ("Instagram", "Call PCC at " + PHONE, "Call PCC at " + PHONE),
                ("LinkedIn", "Call PCC at " + PHONE, "Call PCC at " + PHONE),
                ("LinkedIn", "an intake session", "Go to an intake session"),
                ("LinkedIn", "meet their Adult Ed Navigator, learn about class options and can ask about a fee waiver",
                 "meet your Adult Ed Navigator, learn about your class options and ask about a fee waiver")):
            with self.subTest(post=name, fact=said):
                self.assertIn(said, tidy(self.posts[name]))
                self.assertIn(source, self.page)

    def test_instagram_opening_is_the_one_the_user_chose(self):
        # "can" matters: without it, this would promise a higher paying job.
        self.assertEqual(self.posts["Instagram"].split("\n\n")[0],
                         "No high school diploma? A GED® can open the doors of opportunity to higher "
                         "paying jobs and access to more education. PCC can help you.")

    def test_instagram_image_is_there_and_the_right_size(self):
        self.assertIn(IMAGE, self.sections["Instagram"])
        with open(os.path.join(PROJECT, IMAGE), "rb") as f:
            data = f.read()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", data[16:24]), (1080, 1350))
        self.assertNotIn(getpass.getuser().encode(), data)
        self.assertNotIn(b"/Users/", data)

    def test_money_words_keep_their_limits(self):
        for name, post in self.posts.items():
            for line in post.splitlines():
                with self.subTest(post=name, line=line):
                    if "waiver" in line:
                        self.assertRegex(line, r"may qualify|can ask about")
                    if re.search(r"\bfree\b", line, re.I):
                        self.assertIn("may also be available", line)
                    if "$" in line:
                        self.assertIn("up to $1,500", line)
                        self.assertEqual(line.count("$"), 1)

    def test_every_number_is_on_the_web_page(self):
        for name, post in self.posts.items():
            for number in re.findall(r"\$?\d+(?:[-,.]\d+)*", post.replace(URL, "")):
                with self.subTest(post=name, number=number):
                    self.assertIn(number, self.page)

    def test_steps_are_in_the_same_order_as_the_page(self):
        # The posts no longer list all four steps. Any step a post does mention
        # must still be in the page's order.
        page = self.page[self.page.index("How to get started"):]
        places = [page.index(step) for step in (
            "Apply to PCC", "Take the placement tests", "Go to an intake session", "Register and pay")]
        self.assertEqual(places, sorted(places))
        for name, post in self.posts.items():
            with self.subTest(post=name):
                found = [re.search(step, post, re.I) for step in (
                    r"apply to PCC", r"placement test", r"intake session", r"regist(er|ering) and pay")]
                places = [match.start() for match in found if match]
                self.assertEqual(places, sorted(places))

    def test_each_post_says_to_call_pcc(self):
        for name, post in self.posts.items():
            with self.subTest(post=name):
                self.assertEqual(len(re.findall(r"\bcall PCC at " + PHONE + r"(?![\d-])", post, re.I)), 1)

    def test_no_post_says_to_apply_to_pcc(self):
        # The only "apply" allowed is in the scholarship sentences.
        allowed = ("can apply for a scholarship of up to $1,500", "Eligibility rules apply.")
        for name, post in self.posts.items():
            with self.subTest(post=name):
                post = tidy(post)
                for words in allowed:
                    post = post.replace(words, "")
                self.assertIsNone(re.search(r"\bappl(y|ying|ied|ies|ication)|\badmissions?\b", post, re.I))

    def test_calling_is_not_labeled_as_a_step(self):
        # PCC's GED page and the web page both say step 1 is "Apply to PCC".
        for name, post in self.posts.items():
            with self.subTest(post=name):
                self.assertIsNone(re.search(r"\bfirst step\b|\bstep (1|one)\b", post, re.I))

    def test_does_not_speak_as_pcc_or_tell_a_story(self):
        # "we" and "our" would sound like PCC. "I" and "my" would sound like a story.
        for name, post in self.posts.items():
            with self.subTest(post=name):
                self.assertIsNone(re.search(r"\b(we|our|ours|us|i|i'm|my|me|he|she|his|her)\b", post, re.I))
                self.assertNotRegex(post, "[\"\u201c\u201d]")

    def test_no_personal_information(self):
        text = self.file.replace(URL, "")
        self.assertNotIn(getpass.getuser(), text)
        self.assertNotIn("/Users/", text)
        self.assertIsNone(re.search(r"\S+@\S+", text))
        # PCC's public number, written exactly this way, is the only one allowed.
        numbers = re.findall(r"(?:\+?1[-. ]*)?\(?\d{3}\)?[-. ]*\d{3}[-. ]*\d{4}", text)
        self.assertEqual(set(numbers), {PHONE})

    def test_file_says_nothing_was_posted(self):
        self.assertIn("Nothing has been posted", self.file)


if __name__ == "__main__":
    unittest.main()
