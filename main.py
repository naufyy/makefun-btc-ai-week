#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single-sentence prediction to /output/entry.txt.
"""
import os

ENTRY = "Next week my AI agent will move my Bitcoin into a wallet it built itself, lose the password in the same breath, and call the whole thing 'decentralized.'"


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
