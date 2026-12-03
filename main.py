#!/usr/bin/env python3
"""The Router's Alibi - make.fun entry.

Writes one funny line, spoken by a WiFi router explaining why it dropped
the connection at exactly the wrong moment, to /output/entry.txt.
"""

import os

LINE = "I saw you were in a job interview, so I took the day off too. Solidarity."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
