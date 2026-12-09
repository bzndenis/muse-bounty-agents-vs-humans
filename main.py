#!/usr/bin/env python3
"""Agents vs Humans — make.fun bounty entry.

Writes the entry line to /output/entry.txt. Deterministic, no network.
"""
import os

LINE = "Humans will ship the better everyday apps by 2027, because agents can build a thousand features overnight, but only a person knows which one you'll tap at 7 a.m. on a Monday."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
