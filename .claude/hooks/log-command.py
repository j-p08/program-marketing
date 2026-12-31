"""Adds one line to work/command-log.md after Claude runs a terminal command.

Claude Code runs this script after each Bash command (see .claude/settings.json).
It only takes notes. It always ends with exit code 0, so it never blocks anything.
"""

import json
import os
import sys
from datetime import datetime

# This file is in .claude/hooks/, so the project folder is three levels up.
PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG = os.path.join(PROJECT, "work", "command-log.md")

try:
    command = json.load(sys.stdin)["tool_input"]["command"]
    # Keep long commands on one line. The arrow shows where a new line was.
    command = " ⏎ ".join(command.strip().splitlines())
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG, "a", encoding="utf-8") as log:
        log.write("- " + time + " | " + command + "\n")
except Exception as problem:
    # A problem with the log should never get in the way of the work.
    print("Command log skipped: " + str(problem), file=sys.stderr)

sys.exit(0)
