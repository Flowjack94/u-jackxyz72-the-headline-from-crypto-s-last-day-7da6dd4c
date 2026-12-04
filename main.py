"""Write the newspaper headline from crypto's last day to /output/entry.txt.

One line, 1-200 characters. Stdlib only; no input files needed.
The headline is fixed text: the joke is the entry, so the program's job
is only to deliver it byte-for-byte to the output file.
"""
import os

HEADLINE = "Crypto Dies at 17; Last Holder Trades 10,000 BTC for One Sandwich, Asks for Extra Pickles"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(HEADLINE)


if __name__ == "__main__":
    main()
