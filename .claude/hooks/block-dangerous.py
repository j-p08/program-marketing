"""Blocks dangerous terminal commands before Claude runs them.

Claude Code runs this script before every Bash command (see .claude/settings.json).
Exit code 0 = no objection. Exit code 2 = blocked, and Claude sees the message.
"""

import json
import re
import sys

# SAME means "keep looking inside this one command" (stop at ; & | or a new line).
SAME = r"[^;&|\n]*"

# Each rule is a name and the pattern to look for.
RULES = [
    (
        "no 'rm -rf' (it deletes folders permanently)",
        # Finds rm with both -r and -f, in any order: rm -rf, rm -fr, rm -r -f
        r"\brm\b"
        r"(?=" + SAME + r"\s(?:-[a-zA-Z]*[rR]|--recursive\b))"
        r"(?=" + SAME + r"\s(?:-[a-zA-Z]*f|--force\b))",
    ),
    (
        "no 'sudo' (it gives full control of the computer)",
        r"\bsudo\b",
    ),
    (
        "no 'git push --force' (it can overwrite work on GitHub)",
        r"\bgit\b" + SAME + r"\spush\b" + SAME + r"\s(?:--force|-[a-zA-Z]*f)",
    ),
    (
        "no 'git reset --hard' (it throws away unsaved changes)",
        r"\bgit\b" + SAME + r"\sreset\b" + SAME + r"\s--hard\b",
    ),
    (
        "no 'curl' or 'wget' piped into 'sh' or 'bash' (it runs unread code from the internet)",
        r"\b(?:curl|wget)\b[^;\n]*(?<!\|)\|(?!\|)&?\s*(?:\S*/)?(?:ba|z)?sh\b",
    ),
]

PROTECTED = (
    r"(?:(?<!process)\.env(?![\w-])"  # .env files
    r"|settings\.json"  # the Claude Code settings file
    r"|\.claude/hooks"  # the hooks folder
    r"|\.claude/?(?=[\"'\s;&|)]|$)"  # the whole .claude folder
    r"|(?:secret|password|key)[^\s/;&|\"']*(?=[\"'\s;&|)]|$))"  # secret names
)

# The place where a command name can start.
START = r"(?:^|[;&|\n(]|\bxargs\s|-exec\s)\s*"

PROTECTED_MESSAGE = "this command could change a protected file. Ask the human to change it"

# (?i) means capital and small letters count the same.
RULES += [
    # Writing into a protected file with > or >>
    (PROTECTED_MESSAGE, r"(?i)>\|?[ \t]*[^\s;&|<>]*" + PROTECTED),
    # Commands that change, move, or delete files
    (
        PROTECTED_MESSAGE,
        r"(?i)" + START + r"(?:\S*/)?"
        r"(?:(?:rm|mv|cp|tee|touch|truncate|ln|dd|chmod|rsync|install|unlink)\s"
        r"|(?:sed|perl)\b" + SAME + r"\s-[a-z]*i"
        r"|git\b" + SAME + r"\s(?:checkout|restore|rm|mv)\s)" + SAME + PROTECTED,
    ),
    # Small programs typed straight into the terminal
    (
        PROTECTED_MESSAGE,
        r"(?i)" + START + r"(?:\S*/)?(?:python[\d.]*|node|ruby|perl)\b"
        + SAME + r"(?:\s-[a-z]*[ce]\b|<<)[\s\S]*" + PROTECTED,
    ),
]

def main():
    try:
        command = json.load(sys.stdin)["tool_input"]["command"]
    except (ValueError, KeyError, TypeError):
        # If the guard can't read the command, it is safer to stop.
        print("Blocked: the safety hook could not read the command.", file=sys.stderr)
        return 2

    # Join commands that were split over lines with a backslash.
    command = command.replace("\\\n", " ")

    for name, pattern in RULES:
        if re.search(pattern, command):
            print("Blocked by safety rule: " + name + ".", file=sys.stderr)
            return 2

    return 0


sys.exit(main())
