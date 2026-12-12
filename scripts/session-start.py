#!/usr/bin/env python3
import json
import os
import subprocess
import sys


def run_git(kit_dir, args, timeout=2):
    try:
        res = subprocess.run(
            ["git", "-C", kit_dir] + args,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return res.returncode, res.stdout.strip()
    except Exception:
        return 1, ""


def run_gh(kit_dir, args, timeout=3):
    try:
        res = subprocess.run(
            ["gh"] + args,
            cwd=kit_dir,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return res.returncode, res.stdout.strip()
    except Exception:
        return 1, ""


def get_default_branch(kit_dir):
    rc, sym = run_git(kit_dir, ["symbolic-ref", "refs/remotes/origin/HEAD"])
    if rc == 0 and sym.startswith("refs/remotes/origin/"):
        return sym.removeprefix("refs/remotes/origin/")
    return "main"


def make_scripts_executable(kit_dir):
    for root, _, files in os.walk(kit_dir):
        if "/.git" in root or root.endswith(".git"):
            continue
        for name in files:
            if name.endswith(".sh") or name.endswith(".py"):
                path = os.path.join(root, name)
                try:
                    os.chmod(path, os.stat(path).st_mode | 0o111)
                except Exception:
                    pass


def is_evolve_branch_merged(kit_dir, branch, remote_ref):
    # 1. Standard fast-forward / merge commit ancestry
    rc, _ = run_git(kit_dir, ["merge-base", "--is-ancestor", "HEAD", remote_ref])
    if rc == 0:
        return True
    # 2. Squash-merged with identical tree
    rc, _ = run_git(kit_dir, ["diff", "--quiet", "HEAD", remote_ref])
    if rc == 0:
        return True
    # 3. Remote PR branch pruned and GitHub PR is merged
    rc, _ = run_git(kit_dir, ["show-ref", "--verify", "--quiet", f"refs/remotes/origin/{branch}"])
    if rc != 0:
        gh_rc, state = run_gh(kit_dir, ["pr", "view", branch, "--json", "state", "--jq", ".state"])
        if gh_rc == 0 and state.upper() == "MERGED":
            return True
    return False


def emit_warning(msg):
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

    rc, _ = run_git(kit_dir, ["remote", "get-url", "origin"])
    if rc != 0:
        print(json.dumps({}))
        return

    # Fetch latest remote refs quietly (best-effort; offline sessions silently continue)
    run_git(kit_dir, ["fetch", "origin", "--prune", "--quiet"], timeout=4)

    default_branch = get_default_branch(kit_dir)
    remote_ref = f"origin/{default_branch}"

    _, dirty = run_git(kit_dir, ["status", "--porcelain"])
    _, current_branch = run_git(kit_dir, ["rev-parse", "--abbrev-ref", "HEAD"])

    # If parked on a merged evolve/* PR branch with a clean tree, switch back to main
    if not dirty and current_branch.startswith("evolve/"):
        if is_evolve_branch_merged(kit_dir, current_branch, remote_ref):
            co_rc, _ = run_git(kit_dir, ["checkout", default_branch])
            if co_rc == 0:
                current_branch = default_branch

    # Auto fast-forward when on default branch with clean tree and no unpushed local commits
    if not dirty and current_branch == default_branch:
        _, ahead = run_git(kit_dir, ["rev-list", "--count", f"{remote_ref}..HEAD"])
        _, behind = run_git(kit_dir, ["rev-list", "--count", f"HEAD..{remote_ref}"])
        if ahead == "0" and behind.isdigit() and int(behind) > 0:
            ff_rc, _ = run_git(kit_dir, ["merge", "--ff-only", remote_ref])
            if ff_rc == 0:
                make_scripts_executable(kit_dir)
                print(json.dumps({}))
                return

    _, behind = run_git(kit_dir, ["rev-list", "--count", f"HEAD..{remote_ref}"])
    if behind and behind.isdigit() and int(behind) > 0:
        emit_warning(
            f"[agent-kit] `agent-kit` is {behind} commit(s) behind `{remote_ref}` "
            f"(branch `{current_branch}` could not auto-update). "
            "Ask the user if they want to run "
            "`~/.gemini/config/plugins/agent-kit/scripts/sync-kit.sh --pull`."
        )
        return

    print(json.dumps({}))


if __name__ == "__main__":
    main()
