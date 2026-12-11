"""One line for 2027: Bitcoin and AI (variant 3).

A dated, checkable prediction: a public company disclosing bitcoin
spent by its AI agents on compute, with an honest probability.
"""

LINE = (
    "By Dec 31, 2027, a public company will disclose bitcoin its AI "
    "agents spent on compute with no human approving each payment; "
    "I put it at 45%, and the audit trail will speak first."
)

assert len(LINE) <= 200, len(LINE)
assert "\n" not in LINE


import os


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
