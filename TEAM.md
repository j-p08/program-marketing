# My agent team

This team builds what is in `SPEC.md`: one web page, a flyer, three social media posts, and a video script. The web page comes first.

```
Me -> Team lead -> Planner -> Team lead -> Builder -> Tester
Tester -> pass     -> Commit -> next task
Tester -> revise   -> Builder (max 3 tries)
Tester -> escalate -> Me: decide
All tasks done     -> Me: approve
```

## 1. Contracts

| | Team lead | Planner | Builder | Tester |
|---|---|---|---|---|
| **Purpose** | Hand out tasks and keep track | Turn the spec into small tasks | Do one task at a time | Check each finished task |
| **Input** | My goal, `SPEC.md`, and the files in `work/` | `SPEC.md`, plus the team lead's reason if the list is sent back | `SPEC.md`, the current task, PCC's website, and the Tester's reason if it is a retry | `SPEC.md`, the current task, the finished work, and `build-notes.md` |
| **Output** | `status.md` and commits | `tasks.md` | The page, flyer, posts, or script, plus `build-notes.md` | `test-report.md` with pass, revise, or escalate, and the reason |
| **Allowed** | Check the task list, count tries, commit passed work | Read the project and put tasks in order | Create and edit the files the task needs | Open the page, try it at phone size, click links, scan the QR code, compare facts with PCC's website |
| **Never** | Build, test, or skip a human gate | Write code, or add anything on the "Not in version 1" list | Make up facts, use PCC's logo, collect personal information, or commit | Edit the app's code or fix problems itself |
| **Done means** | Every task has passed or I dropped it, and I gave final approval | Every must-have feature has a task, and every task has a clear Done means | The task's Done means is met, and the notes say what changed and give a source link for each fact | Every point in the task's Done means was checked and one answer is written |
| **Limit** | Sends the task list back once at most, then asks me | 10 tasks at most | One task at a time, 3 tries per task | One report per try |

## 2. Artifacts

| File in `work/` | Who writes it | Who reads it |
|---|---|---|
| `tasks.md` | Planner | Team lead, Builder, Tester |
| `build-notes.md` | Builder | Tester, Team lead |
| `test-report.md` | Tester | Team lead, Builder |
| `status.md` | Team lead | Me, Planner, Builder, Tester |

`status.md` holds the current task, the number of tries, what is waiting for my approval, and open questions for me.

## 3. Workflow

1. The team lead asks the Planner for tasks, then checks `tasks.md` against `SPEC.md`. If something is wrong, the reason goes in `status.md` and the list goes back to the Planner.
2. The team lead writes the current task in `status.md` and gives it to the Builder.
3. The team lead sends the finished task to the Tester.
4. The Tester gives one answer:
   - **Pass:** the team lead commits the work and moves to the next task.
   - **Revise:** the team lead adds 1 to the tries, and the task goes back to the Builder with the reason.
   - **Escalate:** the team lead writes the question in `status.md`, and the team stops and asks me. I choose to retry, change, or drop the task. If the task continues, the tries start again at 0.
5. When all tasks are done, the team lead asks me for final approval.

The team lead updates `work/status.md` after every step.

## 4. Fixed rules

- No code is committed without a pass from the Tester.
- The Tester never edits the app's code.
- A task gets at most 3 tries. The team lead counts them. After the 3rd failure, escalate to me, even if the Tester says revise.
- Never use "keep improving" as a goal. Every task has a clear Done means.

## 5. Human gates

Always ask me before:

- **Making anything public**, such as turning on GitHub Pages, making the GitHub project public, or posting on social media
- **Uploading to GitHub**, because uploads change the live page once it is online
- **Installing any new package or tool**
- **Spending money**
- **Deleting data**, including any file
- **Contacting real people**, such as PCC staff or the three people who will read the page

I also give final approval when all tasks are done.
