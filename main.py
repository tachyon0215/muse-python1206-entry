#!/usr/bin/env python3
"""Best One Line of Python entry: a complete Sudoku solver in one line.

The sprint asks for a single line of Python (at most 500 characters) that
does something surprising, clever or genuinely useful. This program writes
that line, newline-terminated, to entry.txt inside the directory named by
MAKEFUN_OUTPUT_DIR (default /output).

The line itself solves the classic example Sudoku (the one whose unique
solution starts 534678912...) by plain backtracking: a recursive lambda
finds the first empty cell, tries every digit that is absent from that
cell's row, column and 3x3 box, and keeps the first branch that completes
the grid. No exec, no semicolon chains: one expression, standard library
only (in fact, no imports at all).
"""

import os
from pathlib import Path

ONE_LINE = 'print((lambda R: R(R, "530070000600195000098000060800060003400803001700020006060000280000419005000080079"))(lambda f, b: b if (i := b.find("0")) < 0 else next((x for d in "123456789" if d not in {b[i // 9 * 9 + j] for j in range(9)} | {b[j * 9 + i % 9] for j in range(9)} | {b[(i // 27 * 3 + j // 3) * 9 + i % 9 // 3 * 3 + j % 3] for j in range(9)} for x in [f(f, b[:i] + d + b[i + 1:])] if x), None)))'

MAX_CHARS = 500

EXPECTED_SOLUTION = (
    "534678912672195348198342567859761423426853791713924856"
    "961537284287419635345286179"
)


def ensure_valid(text: str) -> None:
    """Sprint guard rails, checked before anything is written.

    The gate wants UTF-8 text of 1..500 characters on a single line, and
    the judge wants a line that would run as written, so this compiles the
    line and actually executes it, comparing its printed grid with the
    puzzle's known unique solution. A line that drifted from the verified
    solver raises here instead of producing a silently unscorable entry.
    """
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"line is {len(text)} chars, must be 1..{MAX_CHARS}")
    if text.count("\n") or text.count("\r"):
        raise ValueError("entry must fit on one line")
    if text != text.strip():
        raise ValueError("line must not be padded with whitespace")
    compile(text, "<entry>", "exec")
    import io
    from contextlib import redirect_stdout

    buf = io.StringIO()
    with redirect_stdout(buf):
        exec(compile(text, "<entry>", "exec"), {})
    if buf.getvalue().strip() != EXPECTED_SOLUTION:
        raise ValueError("line no longer prints the verified Sudoku solution")


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    ensure_valid(ONE_LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((ONE_LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
