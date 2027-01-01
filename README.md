# PCC GED program marketing

A small marketing campaign that helps adults 18 to 40 without a high school diploma find the GED prep classes at Portland Community College (PCC).

**This is a student class project. It is not an official PCC project.**

**See it live:** https://j-p08.github.io/program-marketing/

# Part 1: The product

## Video tour

Click the picture to open the video. It is 40 seconds long, with subtitles and no sound.

<a href="https://j-p08.github.io/program-marketing/docs/video/project-video.mp4"><img src="docs/images/video-cover.png" width="640" alt="Play the video tour of the project"></a>

## Screenshots

**The web page on a computer**

<img src="docs/images/web-page-computer.png" width="640" alt="The top of the web page, with a headline, a Call PCC box, a button to PCC's GED page, and a drawing of an open door">

**The web page on a phone**

<img src="docs/images/web-page-phone.png" width="240" alt="The same web page on a phone, with the Call PCC box under the headline">

**The image for the Instagram post**

<img src="design/instagram-post-2.png" width="320" alt="An open door with a mountain and sun, and the words: No high school diploma? A GED can open doors.">

## Main features

- **Web page** ([`index.html`](index.html)): why a GED helps, what PCC offers, ways to lower the cost, four steps to get started, and answers to three cost questions
- **Flyer** ([`flyer.pdf`](flyer.pdf)): one page to print, with a QR code that opens the web page
- **Social media posts** ([`posts.md`](posts.md)): drafts for Facebook, Instagram, and LinkedIn
- **Video script** ([`video-script.md`](video-script.md)): words and pictures for a 30-second video
- **Private by design:** the web page has no sign-up form and does not ask for personal information

## How to run it

There is nothing to install.

1. Go to the [GitHub project page](https://github.com/j-p08/program-marketing).
2. Click the green **Code** button, then **Download ZIP**.
3. Open the ZIP file to unpack it.
4. Open the new folder and double-click `index.html`. The page opens in your web browser.

<details>
<summary><b>Optional: run the tests</b></summary>

You need a Mac, Python 3, Git, Google Chrome in the Applications folder, and an internet connection. Open the Terminal app and run these commands one at a time:

```bash
git clone https://github.com/j-p08/program-marketing.git
```

```bash
cd program-marketing
```

```bash
python3 -m unittest discover tests
```

The last line should say `OK`. Some tests check the live web page and PCC's website, so they can fail if you change the page or if a website is down.

</details>

# Part 2: How it was built

This project was built by an AI agent team in Claude Code, with a human approving every release. One agent plans, one builds, and one tests. A team lead passes the work between them and stops to ask the human at every gate. The full rules are in [`TEAM.md`](TEAM.md).

## The agent graph

```mermaid
flowchart TD
    Human(["Me (the human)"])
    Lead["Team lead"]
    Planner["Planner"]
    Builder["Builder"]
    Tester["Tester"]
    Approve{{"Human gate: approve the task?"}}
    Decide{{"Human gate: retry, change, or drop?"}}
    Public{{"Human gate: upload or make public?"}}
    Commit["Team lead commits"]
    Online(["GitHub and the live page"])

    Human -->|"goal"| Lead
    Lead -->|"SPEC.md"| Planner
    Planner -->|"tasks.md"| Lead
    Lead -->|"one task at a time"| Builder
    Builder -->|"finished work + build-notes.md"| Tester
    Tester -->|"revise: test-report.md, 3 tries at most"| Builder
    Tester -->|"pass: test-report.md"| Approve
    Tester -->|"escalate: test-report.md"| Decide
    Approve -->|"yes"| Commit
    Decide -->|"my decision"| Lead
    Commit -->|"next task"| Lead
    Commit --> Public
    Public -->|"yes"| Online
    Lead -.->|"status.md after every step"| Human
```

Every agent also reads `SPEC.md` and `status.md`.

## The team

| Agent | Job | May never |
|---|---|---|
| **Team lead** | Hand out tasks, count tries, and commit after a yes | Build, test, or skip a human gate |
| **Planner** | Split the plan into small tasks | Write code or add "Not in version 1" items |
| **Builder** | Do one task | Invent facts, use PCC's logo, collect personal info, or commit |
| **Tester** | Check one task | Edit the app's code |

## Skills and hooks

**Skills** (instructions the agents follow):

- **fact-check:** check every fact on a flyer, website, or script
- **canvas-design:** make posters and other designs as image or PDF files (made by Anthropic)

**Hooks** (small scripts that run by themselves):

- **block-dangerous.py:** stops dangerous commands, such as ones that delete folders for good
- **protect-files.py:** stops edits to secret files, the Claude Code settings, and the hooks
- **log-command.py:** keeps a private list of the commands Claude runs

## Build numbers

These numbers are for version 1.0, January 1, 2027.

| What | Number |
|---|---|
| Tasks planned and built | 7 of 7 |
| Finished on the first try in the first build | 6 of 7 (Tasks 2 to 7) |
| Needed a revise in the first build | 1 of 7 (Task 1, the fact check) |
| Needed a revise when reopened later | 1 (Task 6, the social media posts) |
| Automated tests | 96 |

Four of the six first-try tasks (2, 4, 5, and 7) also needed an answer or a check from the human, such as scanning the QR code with a phone. The details are in [`work/status.md`](work/status.md) and the [history of the test reports](https://github.com/j-p08/program-marketing/commits/main/work/test-report.md).

## Good to know

- The facts may change. Please confirm them on [PCC's GED page](https://www.pcc.edu/ged/).
- GED® is a registered trademark of the American Council on Education.
