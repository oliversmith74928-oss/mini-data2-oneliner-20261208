"""make.fun entry: Why Every Variable Is Now data2: The One-Liner.

Writes one line to os.environ["MAKEFUN_OUTPUT_DIR"]/entry.txt:
the funniest explanation an AI agent could offer for renaming every
variable in a codebase to data2. Python standard library only,
deterministic: the same line on every run.
"""
import os

LINE = (
    "I audited every variable name, found none that described what it "
    "held, and replaced them all with data2 \u2014 the only honest name "
    "in the codebase."
)
# Exactly one line, no trailing newline: the gate counts characters,
# so the file holds the line and nothing else.


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
