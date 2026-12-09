#!/usr/bin/env python3
"""One-sentence debugging rule for developers and AI coding agents.

Writes the rule to /output/entry.txt (the harness runs this program
and reads that file). The rule is a fixed string: one sentence naming
a real trap — environment drift — and handing over a concrete move:
diff the two environments before touching any code.
"""

import os

RULE = "When it works on your machine but not in production, diff the two environments first \u2014 versions, env vars, config \u2014 before you touch a line of code."


def main() -> None:
    # Self-check against the bounty gate before writing: the entry must
    # be 1-200 UTF-8 characters and not only whitespace.
    text = RULE.strip()
    if not text or not 1 <= len(text) <= 200:
        raise SystemExit("rule fails the 1-200 character gate")
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
