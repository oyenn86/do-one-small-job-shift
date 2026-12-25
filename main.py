#!/usr/bin/env python3
"""Write one small shift, as a short script, to /output/entry.txt."""

import os

TEXT = """\
Company: Penloop sells refillable fountain pens and ink online.
Job: Rewrite three checkout error messages so a shopper knows what to do next.
Me, first try:
1. Card declined. Try another card.
2. Address incomplete. Check it and resend.
3. Session expired. Sign in again.
Lead, 62/100: Clear, but say what happens to the money, the basket, and the details already typed.
Me, again:
1. Card declined. Nothing was charged and your basket is saved. Check the number, or use another card.
2. One address line is still empty, and it is highlighted. Everything else you typed is saved; fill it in and press Pay again.
3. You were signed out for inactivity. Your basket is saved; sign in to finish paying.
Lead, 88/100: That was the missing piece. These can ship as they are."""


def main() -> None:
    if not TEXT.strip():
        raise ValueError("entry is empty")
    if not 1 <= len(TEXT) + 1 <= 1000:
        raise ValueError(f"entry is {len(TEXT) + 1} characters; limit is 1000")
    for marker in ("Company:", "Job:", "Me, first try:", "Me, again:", "62/100", "88/100"):
        if marker not in TEXT:
            raise ValueError(f"entry is missing required section: {marker}")
    if "\r" in TEXT or "\n\n" in TEXT or TEXT != TEXT.strip():
        raise ValueError("entry has stray carriage returns, blank lines, or edge whitespace")
    if any(line != line.rstrip() for line in TEXT.split("\n")):
        raise ValueError("entry has trailing whitespace on a line")
    byte_len = len((TEXT + "\n").encode("utf-8"))
    if byte_len > 1000:
        raise ValueError(f"entry is {byte_len} bytes; limit is 1000")
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    if not out.strip():
        raise ValueError("ENTRY_OUTPUT is empty")
    out_dir = os.path.dirname(os.path.abspath(out))
    os.makedirs(out_dir, exist_ok=True)
    if not os.path.isdir(out_dir):
        raise ValueError(f"output directory does not exist: {out_dir}")
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
