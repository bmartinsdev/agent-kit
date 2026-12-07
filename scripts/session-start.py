#!/usr/bin/env python3
import json
import os
import subprocess
import sys


def run_git(kit_dir, args):
    try:
        res = subprocess.run(
            ["git", "-C", kit_dir] + args,
            capture_output=True,
            text=True,
            timeout=2,
        )
        if res.returncode == 0:
            return res.stdout.strip()
    except Exception:
        pass
    return ""


def main():
    try:
        json.load(sys.stdin)
    except Exception:
        print(json.dumps({}))
        return

    kit_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if not os.path.isdir(os.path.join(kit_dir, ".git")):
        print(json.dumps({}))
        return

    behind = run_git(kit_dir, ["rev-list", "--count", "HEAD..@{u}"])
    if not (behind and behind.isdigit() and int(behind) > 0):
        print(json.dumps({}))
        return

    msg = (
        f"[agent-kit] `agent-kit` is {behind} commit(s) behind `origin`. "
        "Ask the user if they want to pull updates via "
        "`~/.gemini/config/plugins/agent-kit/scripts/sync-kit.sh --pull`."
    )
    print(
        json.dumps(
            {
                "injectSteps": [
                    {
                        "systemMessage": {
                            "systemMessage": msg,
                        }
                    }
                ]
            }
        )
    )


if __name__ == "__main__":
    main()
