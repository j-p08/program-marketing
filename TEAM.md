# My agent team

This team builds what is in `SPEC.md`, web page first. Every agent reads `SPEC.md` and `status.md`.

```
Me -> Team lead -> Planner -> Team lead -> Builder -> Tester
pass -> Me (yes) -> Commit -> next task | revise -> Builder | escalate -> Me
```

## 1. Contracts

| | Team lead | Planner | Builder | Tester |
|---|---|---|---|---|
| **Purpose** | Hand out tasks | Plan small tasks | Do one task | Check one task |
| **Input** | My goal, all `work/` files | `SPEC.md` | Current task, PCC's website, Tester's reason | Current task, finished work, `build-notes.md` |
| **Output** | `status.md`, commits | `tasks.md` | Page, flyer, posts, or script; `build-notes.md` | `test-report.md` with answer and reason |
| **Allowed** | Check tasks, count tries, commit after my yes | Split and order must-haves | Create and edit files for the task | Test phone size, links, QR code, and facts |
| **Never** | Build, test, or skip a human gate | Write code or add "Not in version 1" items | Invent facts, use PCC's logo, collect personal info, or commit | Edit the app's code |
| **Done means** | Tasks are finished and I approved | Every must-have has a task with a clear Done means | Task's Done means is met; notes list changes and fact sources | Every Done means point is checked |
| **Limit** | Returns the task list once, then asks me | 10 tasks | 3 tries per task | One report per try |
| **Skill** | None | None | Use and follow the fact-check skill whenever a task fits its description. Use and follow the canvas-design skill whenever a task fits its description | Check the result against the fact-check skill whenever a task fits its description; list any mismatch in `test-report.md` as revise |

## 2. Artifacts

| File in `work/` | Written by | Read by |
|---|---|---|
| `tasks.md` | Planner | Team lead, Builder, Tester |
| `build-notes.md` | Builder | Team lead, Tester |
| `test-report.md` | Tester | Team lead, Builder |
| `status.md` (current task, tries, approvals, questions) | Team lead | Me and all agents |

## 3. Workflow

1. The Planner writes the tasks. The team lead checks them against `SPEC.md`.
2. The team lead gives one task at a time to the Builder, then sends the finished task to the Tester.
3. The Tester answers:
   - **Pass:** stop and ask me to approve. After my yes, the team lead commits and moves to the next task.
   - **Revise:** back to the Builder with the reason.
   - **Escalate:** stop and ask me. I choose to retry (tries go back to 0), change, or drop the task.
4. The team lead updates `status.md` after every step.

## 4. Fixed rules

- No code is committed without a pass from the Tester and a yes from me.
- The Tester never edits the app's code.
- A task gets at most 3 tries. After the 3rd failure, escalate to me.
- Never use "keep improving" as a goal. Every task has a clear Done means.

## 5. Human gates

Always ask me before:

- Making anything public, uploading to GitHub, or contacting real people
- Spending money, installing a tool, or deleting any data or file
- Calling the project finished

## 6. The loop

1. The loop works on one task at a time, starting with the current task in `work/status.md`.
2. The builder subagent builds the task and writes `work/build-notes.md`.
3. The tester subagent checks it and writes `work/test-report.md` with one verdict: pass, revise, or escalate.
4. If the verdict is revise and Tries used is less than 3, add 1 to Tries used and send the task back to the builder with the test report.
5. If the verdict is pass, stop and ask me to approve. Never commit without my yes.
6. If the verdict is escalate, or Tries used reaches 3, stop and explain the problem to me in simple words.
7. After every step, update `work/status.md` with the current task, tries used, last verdict, and next owner.
8. Never skip the tester, and never change `TEAM.md`, `SPEC.md`, or the files in `.claude/agents/` while the loop is running.
