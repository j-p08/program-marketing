"""Stops Claude from changing protected files.

Claude Code runs this script before every Edit or Write (see .claude/settings.json).
Exit code 0 = no objection. Exit code 2 = blocked, and Claude sees the message.
"""

import json
import os
import sys

MESSAGE = "This file is protected by a hook. Ask the human to change it."
SECRET_WORDS = ("secret", "password", "key")


def is_protected(path):
    # Small letters only, so "API_KEY.txt" and "api_key.txt" count the same.
    path = path.lower()
    name = os.path.basename(path)

    # .env files, such as .env, .env.local, and prod.env
    if name.startswith(".env.") or name.endswith(".env"):
        return True

    # Files with secret, password, or key in the name
    if any(word in name for word in SECRET_WORDS):
        return True

    # The Claude Code settings file, and everything in the hooks folder
    return path.endswith("/.claude/settings.json") or "/.claude/hooks/" in path


def main():
    try:
        data = json.load(sys.stdin)
        path = os.path.join(data.get("cwd") or os.getcwd(), data["tool_input"]["file_path"])
    except (ValueError, KeyError, TypeError, AttributeError):
        # If the guard can't read the file path, it is safer to stop.
        print("Blocked: the file guard could not read the file path.", file=sys.stderr)
        return 2

    # Check the path as written (tidied up), and also where it really leads,
    # in case it is a shortcut (a "symlink") to a protected file.
    if is_protected(os.path.normpath(path)) or is_protected(os.path.realpath(path)):
        print(MESSAGE, file=sys.stderr)
        return 2

    return 0


sys.exit(main())
