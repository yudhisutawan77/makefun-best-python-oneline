"""Best One Line of Python — writes the winning one-liner to entry.txt.

The one-liner itself is a complete Roman-numeral parser in a single
expression: a walrus-bound value table plus the subtractive rule
(a numeral is subtracted when the next one is larger), folded with sum().
"""

import os

# The entry: one line of Python, 162 characters. MMXXVI -> 2026.
ENTRY = "print(sum((d:={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000})[c]*(1 if i==len(s)-1 or d[s[i+1]]<=d[c] else -1) for s in ['MMXXVI'] for i,c in enumerate(s)))"


def resolve_output():
    """Resolve where entry.txt goes: ENTRY_OUT, then MAKEFUN_OUTPUT_DIR,
    then /output/entry.txt, then the working directory as a last resort."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def write_entry():
    """Write the one-liner to the resolved output path (UTF-8, one line)."""
    target = resolve_output()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return target


def main():
    target = write_entry()
    print(f"wrote entry to {target} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
