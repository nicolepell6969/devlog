#!/usr/bin/env python3
"""Tambah satu entri ke DEVLOG.md — catatan ngoding harian otomatis.

Dipanggil berkali-kali per hari oleh workflow; tiap panggilan menambah satu
baris bertanda waktu (WIB) + satu kutipan pemrograman acak.
"""
from __future__ import annotations

import datetime as dt
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOG = ROOT / "DEVLOG.md"

QUOTES = [
    "Talk is cheap. Show me the code. — Linus Torvalds",
    "Programs must be written for people to read. — Abelson & Sussman",
    "Simplicity is the soul of efficiency. — Austin Freeman",
    "First, solve the problem. Then, write the code. — John Johnson",
    "Make it work, make it right, make it fast. — Kent Beck",
    "Code is like humor. When you have to explain it, it's bad. — Cory House",
    "Deleted code is debugged code. — Jeff Sickel",
    "The best error message is the one that never shows up. — Thomas Fuchs",
    "Premature optimization is the root of all evil. — Donald Knuth",
    "Good code is its own best documentation. — Steve McConnell",
    "Programming isn't about what you know; it's about what you can figure out. — Chris Pine",
    "The most disastrous thing is to use a computer as a TV. — anon",
    "Experience is the name everyone gives to their mistakes. — Oscar Wilde",
    "Weeks of coding can save you hours of planning. — anon",
    "A good programmer looks both ways before crossing a one-way street. — Doug Linder",
]


def wib_now() -> dt.datetime:
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=7)))


def main() -> None:
    now = wib_now()
    day_header = f"\n## {now:%Y-%m-%d}\n"
    if LOG.exists():
        text = LOG.read_text(encoding="utf-8")
    else:
        text = "# Dev Log\n\nCatatan ngoding harian.\n"
    if day_header not in text:
        text += day_header
    quote = random.choice(QUOTES)
    text += f"- {now:%H:%M:%S} WIB — {quote}\n"
    LOG.write_text(text, encoding="utf-8")
    print(f"appended entry for {now:%Y-%m-%d %H:%M:%S} WIB")


if __name__ == "__main__":
    main()
