#!/usr/bin/env python3
"""Check Jeena post copy against the house content rules. No model, no tokens.

Usage: jeena_lint.py FILE [FILE...]   (or pipe text on stdin)
Exit 1 if any rule is broken.
"""
import re
import sys

RULES = [
    ("em/en dash", r"[–—]"),
    ("emoji", r"[\U0001F300-\U0001FAFF☀-➿]"),
    ("Cantt / address", r"\bcantt\b|\bstreet\b|\broad\b|\bblock [a-z]\b|\bphase \d"),
    ("price or fee", r"\b(rs\.?|pkr|usd|cad|\$)\s?\d|\bfees?\b|\bprices?\b|\brates?\b|\bper session\b"),
    ("WhatsApp", r"whats\s?app|wa\.me"),
    ("outdoor advice", r"\b(go for a walk|take a walk|walking outside|get outside|go outside|outdoors|fresh air|nature walk)\b"),
    ("excluded service", r"new mothers support|impact for kids"),
    ("'well researched'", r"well[- ]researched"),
    ("AI-tell word", r"\b(delve|leverage|resonates?|seamless|robust|holistic|foster|navigate|underscores?|testament|landscape|crucial|pivotal|elevate|unlock|empower)\w*"),
    ("'in today's world'", r"in today'?s world"),
    ("empty intensifier", r"\b(deeply|truly|passionate about|thrilled|excited to)\b"),
    ("throat-clearing", r"it'?s worth noting|that said,"),
    ("'not just X but Y'", r"\bnot just\b[^.]{0,60}\bbut\b"),
    ("first person singular", r"(?<![\w'])(I|I'm|I've|my)(?![\w'])"),
]


def check(name, text):
    problems = 0
    for lineno, line in enumerate(text.splitlines(), 1):
        for label, pattern in RULES:
            flags = 0 if label == "first person singular" else re.IGNORECASE
            for m in re.finditer(pattern, line, flags):
                problems += 1
                print(f"{name}:{lineno}: {label}: '{m.group(0)}'  | {line.strip()[:90]}")
    return problems


def main():
    total = 0
    if len(sys.argv) > 1:
        for path in sys.argv[1:]:
            with open(path, encoding="utf-8") as f:
                total += check(path, f.read())
    else:
        total += check("<stdin>", sys.stdin.read())
    print("PASS: no rule breaks found" if total == 0 else f"FAIL: {total} rule break(s)")
    print("Not checked by script: unexplained jargon, over-explaining, invented facts, OCD stereotypes. Those need a reader.")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
