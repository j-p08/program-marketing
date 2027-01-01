# Checks Task 7: "Write the video script".
# How to run it, from the project folder (needs a Mac and internet):
#   python3 -B -m unittest discover -s tests -v
#
# These tests only read the project. The timing test makes a sound file in a
# temporary folder, plays nothing, and removes the folder afterwards.
#
# They cannot prove how long a real person takes, or that nothing was filmed
# somewhere else. The Mac voice is only an estimate. A person has to time it.
#
# Updated January 1, 2027: the user decided the video should tell people to call
# PCC instead of applying. PCC's own step 1 is still "Apply to PCC", so the script
# must not label calling as a step. The voice says the phone number. The Mac voice
# reads it one digit at a time, so the timing test counts all ten digits.

import getpass
import os
import re
import subprocess
import tempfile
import unittest
from html.parser import HTMLParser

URL = "https://j-p08.github.io/program-marketing/"
SHOWN = "j-p08.github.io/program-marketing"
PHONE = "971-722-6255"  # PCC's public GED number, on https://www.pcc.edu/ged/
PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(PROJECT, "video-script.md")
PAGE = os.path.join(PROJECT, "index.html")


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
    return re.sub(r"\s+", " ", text).strip()


def spoken_words(text):
    """Count the words, with each digit of the phone number as its own word."""
    return len(text.replace(PHONE, " ".join(PHONE.replace("-", ""))).split())


def seconds(clock):
    minutes, secs = clock.split(":")
    return int(minutes) * 60 + int(secs)


class VideoScript(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(SCRIPT, encoding="utf-8") as f:
            cls.file = f.read()
        with open(PAGE, encoding="utf-8") as f:
            reader = Words()
            reader.feed(f.read())
        cls.page = tidy("".join(reader.found))
        cls.rows = [[c.strip() for c in line.strip().strip("|").split("|")]
                    for line in cls.file.splitlines() if re.match(r"\| \d+\. ", line)]
        cls.said = " ".join(row[2] for row in cls.rows)
        cls.aloud = " ".join(line[1:].strip() for line in cls.file.splitlines()
                             if line.startswith(">") and line[1:].strip())

    def test_word_count(self):
        count = len(self.said.split())
        self.assertTrue(65 <= count <= 80, count)
        self.assertTrue(65 <= spoken_words(self.said) <= 80, spoken_words(self.said))
        self.assertIn("{} spoken words".format(count), self.file)

    def test_read_aloud_copy_is_the_same_as_the_table(self):
        self.assertEqual(self.aloud, self.said)

    def test_every_part_has_words_said_and_on_screen(self):
        self.assertGreater(len(self.rows), 1)
        for row in self.rows:
            with self.subTest(part=row[0]):
                self.assertEqual(len(row), 4)
                self.assertTrue(all(row))

    def test_part_times_add_up(self):
        clock, total = 0, 0
        for row in self.rows:
            with self.subTest(part=row[0]):
                start, end, length = re.match(
                    r"(\d+:\d\d) to (\d+:\d\d) \((\d+) seconds\)$", row[1]).groups()
                self.assertEqual(seconds(start), clock)
                self.assertEqual(seconds(end) - seconds(start), int(length))
                clock, total = seconds(end), total + int(length)
        self.assertEqual((clock, total), (30, 30))

    def test_mac_voice_can_read_it_in_25_to_30_seconds(self):
        # 150 words a minute is a calm pace. This is an estimate, not proof.
        with tempfile.TemporaryDirectory() as folder:
            sound = os.path.join(folder, "voice.aiff")
            subprocess.run(["say", "-r", "150", "-o", sound, self.aloud], check=True, timeout=90)
            info = subprocess.run(["afinfo", sound], check=True, stdout=subprocess.PIPE,
                                  timeout=30).stdout.decode()
        length = float(re.search(r"estimated duration: ([\d.]+)", info).group(1))
        self.assertTrue(25 <= length <= 30, length)

    def test_each_part_fits_its_time(self):
        # No part may need more than 3 words a second (180 words a minute).
        for row in self.rows:
            with self.subTest(part=row[0]):
                length = int(re.search(r"\((\d+) seconds\)", row[1]).group(1))
                self.assertLessEqual(spoken_words(row[2]) / length, 3)

    def test_ends_with_first_step_and_web_address(self):
        last = self.rows[-1]
        self.assertEqual(last[2], "Ready to start? Call PCC at " + PHONE + ". Or visit the web page on your screen.")
        self.assertIn("**Ready to start? Call PCC**", last[3])
        self.assertIn("**" + PHONE + "**", last[3])
        self.assertIn("**" + SHOWN + "**", last[3])

    def test_does_not_say_to_apply_or_call_it_a_step(self):
        main_point = re.search(r"\*\*Main point:\*\* (.+)", self.file).group(1)
        for text in [main_point, self.said] + [" ".join(row) for row in self.rows]:
            with self.subTest(text=text):
                self.assertIsNone(re.search(r"\bappl(y|ying|ied|ies|ication)|\badmissions?\b", text, re.I))
                self.assertIsNone(re.search(r"\bfirst step\b|\bstep (1|one)\b", text, re.I))

    def test_shown_address_opens_the_page(self):
        result = subprocess.run(["curl", "-q", "-sS", "-L", "--max-time", "30", "-o", os.devnull,
                                 "-w", "%{http_code} %{url_effective}", SHOWN],
                                stdout=subprocess.PIPE, timeout=60)
        self.assertEqual(result.stdout.decode(), "200 " + URL)

    def test_facts_are_on_the_web_page(self):
        for said, source in (
                ("can open the door to a better job or college",
                 "can open the door to a better job or college"),
                ("help you get ready for the GED test",
                 "can help you get ready for the test, in person or online"),
                ("reading, writing, math, social studies and science",
                 "reading, writing, math, social studies and science"),
                ("in person or online", "Take classes in person or online"),
                ("You may qualify for a class fee waiver.", "You may qualify for a class fee waiver."),
                ("Call PCC at " + PHONE, "Call PCC at " + PHONE)):
            with self.subTest(fact=said):
                self.assertIn(said, self.said)
                self.assertIn(source, self.page)
        # The page must still show how to get started, for people who visit it.
        self.assertIn("How to get started Apply to PCC", self.page)

    def test_no_prices_or_promises(self):
        shown = self.said + " ".join(row[3] for row in self.rows)
        self.assertNotRegex(shown, r"(?i)\$|\bfree\b|guarantee|\bwill\b")
        for place in re.finditer(r"fee waiver", shown):
            self.assertIn("may qualify", shown[max(0, place.start() - 30):place.start()])

    def test_student_note_is_on_screen_the_whole_time(self):
        line = next(l for l in self.file.splitlines() if l.startswith("**On screen the whole time:**"))
        self.assertIn("Student class project. Not an official PCC video.", line)

    def test_does_not_speak_as_pcc_or_tell_a_story(self):
        self.assertIsNone(re.search(r"\b(we|our|ours|us|i|i'm|my|me|he|she|his|her)\b", self.said, re.I))

    def test_logo_is_only_mentioned_to_forbid_it(self):
        for line in self.file.splitlines():
            if "logo" in line.lower():
                self.assertIn("Do not use PCC's logo", line)

    def test_no_personal_information(self):
        text = self.file.replace(URL, "").replace(SHOWN, "")
        self.assertNotIn(getpass.getuser(), text)
        self.assertNotIn("/Users/", text)
        self.assertIsNone(re.search(r"\S+@\S+", text))
        # PCC's public number, written exactly this way, is the only one allowed.
        numbers = re.findall(r"(?:\+?1[-. ]*)?\(?\d{3}\)?[-. ]*\d{3}[-. ]*\d{4}", text)
        self.assertEqual(set(numbers), {PHONE})

    def test_only_a_script(self):
        self.assertIn("Nothing has been filmed, recorded, edited, or uploaded.", self.file)
        media = (".mp4", ".mov", ".m4v", ".avi", ".webm", ".m4a", ".mp3", ".wav", ".aiff")
        for folder, subfolders, names in os.walk(PROJECT):
            subfolders[:] = [s for s in subfolders if s != ".git"]
            for name in names:
                # The user allowed this one file on January 1, 2027. It is a tour
                # of the project in the README, not the campaign video.
                path = os.path.relpath(os.path.join(folder, name), PROJECT)
                if path == os.path.join("docs", "video", "project-video.mp4"):
                    continue
                self.assertFalse(name.lower().endswith(media), path)


if __name__ == "__main__":
    unittest.main()
