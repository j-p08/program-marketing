# My agent team

This team builds what is in `SPEC.md`: one web page, a flyer, three social media posts, and a video script. The web page comes first.

```
Me -> Team lead -> Planner -> Builder -> Tester
Tester -> pass     -> Commit -> next task
Tester -> revise   -> Builder (max 3 tries)
Tester -> escalate -> Me
```

## 1. Contracts

| | Planner | Builder | Tester |
|---|---|---|---|
| **Purpose** | Turn the spec into small tasks | Do one task at a time | Check each finished task |
| **Input** | `SPEC.md` | One task from `work/tasks.md`, plus the Tester's reason if it is a retry | The task, the finished work, and `work/build-notes.md` |
| **Output** | `work/tasks.md` | The page, flyer, posts, or script, plus `work/build-notes.md` | `work/test-report.md` with pass, revise, or escalate, and the reason |
| **Allowed** | Read the project and put tasks in order | Create and edit the files the task needs | Open the page, try it at phone size, click links, scan the QR code, compare facts with PCC's website |
| **Never** | Write code, or add anything on the "Not in version 1" list | Make up facts, use PCC's logo, collect personal information, or commit | Edit the app's code or fix problems itself |
| **Done means** | Every must-have feature has a task, and every task has a clear Done means | The task's Done means is met and the notes say what changed | Every point in the task's Done means was checked and one answer is written |
| **Limit** | 10 tasks at most | One task at a time, 3 tries per task | One report per try |

## 2. Artifacts

| File in `work/` | Who writes it | Who reads it |
|---|---|---|
| `tasks.md` | Planner | Team lead, Builder, Tester |
| `build-notes.md` | Builder | Tester, Team lead |
| `test-report.md` | Tester | Team lead, Builder |
| `status.md` | Team lead | Me, Team lead |

## 3. Workflow

1. The team lead asks the Planner for tasks.
2. The team lead gives one task to the Builder.
3. The team lead sends the finished task to the Tester.
4. The Tester gives one answer:
   - **Pass:** the team lead commits the work and moves to the next task.
   - **Revise:** the task goes back to the Builder with the reason.
   - **Escalate:** the team stops and asks me.

The team lead updates `work/status.md` after every step.

## 4. Fixed rules

- No code is committed without a pass from the Tester.
- The Tester never edits the app's code.
- A task gets at most 3 tries. After the 3rd failure, escalate to me.
- Never use "keep improving" as a goal. Every task has a clear Done means.

## 5. Human gates

Always ask me before:

- **Making anything public**, such as turning on GitHub Pages, making the GitHub project public, or posting on social media
- **Spending money**
- **Deleting data**, including any file
- **Contacting real people**, such as PCC staff or the three people who will read the page
