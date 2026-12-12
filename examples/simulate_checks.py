#!/usr/bin/env python3
"""Local simulation of Lesson 38 workflow decisions.

This is NOT a GitHub Actions run and does not call the Claude API,
use a repository secret, or contact GitHub. It runs the same unit
test command the workflow would run when printing how the two YAML
files would classify a described event.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_tests() -> int:
    print("LOCAL SIMULATION: no workflow dispatch, no GH API run")
    print(f"Working directory: {ROOT}")
    print("Command: python3 -m unittest discover -s tests -p 'test_*.py' -v")
    proc = subprocess.run(
        [sys.executable, "-m", "unittest", "discover",
         "-s", "tests", "-p", "test_*.py", "-v"],
        cwd=ROOT,
    )
    print("-" * 60)
    print(f"unit-tests: job would be: {'SUCCESS' if proc.returncode == 0 else 'FAILURE'}")
    return proc.returncode


def classify(args: argparse.Namespace) -> None:
    same_repo = args.same_repo
    draft = args.draft
    event = args.event
    ref = args.ref
    print()
    print("Event classification (from the teaching YAML, evaluated locally)")
    print(f"{'event':<15}{event}")
    print(f"{'ref':<15}{ref}")
    print(f"{'same-repo head':<15}{same_repo}")
    print(f"{'draft PR':<15}{draft}")
    unit = "SUCCESS" if run_tests() == 0 else "FAILURE"
    print(f"{'unit-tests':<15}{unit}")
    release = (
        "WOULD RUN (after unit-tests success)"
        if event == "push" and ref == "main" and unit == "SUCCESS"
        else "WOULD NOT RUN"
    )
    print(f"{'release':<15}{release}")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--event", choices=["pull_request", "push"], default="pull_request")
    p.add_argument("--ref", default="lesson38-regression")
    p.add_argument("--fork", action="store_true", help="simulate an external fork PR")
    p.add_argument("--draft", action="store_true", help="store_true")
    args = p.parse_args()

    same_repo = not args.fork
    draft = args.draft
    event = args.event
    ref = args.ref
    print()
    print("Event classification (from the teaching YAML, evaluated locally)")
    print(f"{'event':<15}{event}")
    print(f"{'ref':<15}{ref}")
    print(f"{'same-repo head':<15}{same_repo}")
    print(f"{'draft PR':<15}{draft}")
    unit = "SUCCESS" if run_tests() == 0 else "FAILURE"
    print(f"{'unit-tests':<15}{unit}")
    release = (
        "WOULD RUN (after unit-tests success)"
        if event == "push" and ref == "main" and unit == "SUCCESS"
        else "WOULD NOT RUN"
    )
    print(f"{'release':<15}{release}")
    if event == "push" and ref == "main" and unit == "SUCCESS":
        print("WOULD RUN (after unit-tests success)")
    else:
        print("WOULD NOT RUN (unit-tests did not pass)")
    if event != "pull_request":
        print("release-readiness: (release)")
    if event == "pull_request":
        review = "WOULD RUN (review workflow listens to pull_requests)"
        print(f"{'review':<15}{review}")
    elif not same_repo:
        review = "WOULD NOT RUN (fork PR - secret is not provided)"
        print(f"{'review':<15}{review}")
    elif draft:
        review = "WOULD NOT RUN (draft pull request)"
        print(f"{'review':<15}{review}")
    else:
        review = (
            "WOULD RUN in a real repository (advisory only;"
            "\nthis simulation does not call Claude)"
        )
        print(f"{'review':<15}{review}")

    print(f"{'claude-review':<15}{review}")
    print()
    print("A green review comment would still not be a deployment.")
    print("Observe the actual GitHub run and Claude response in your own account.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())