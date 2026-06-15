from pathlib import Path
import argparse

from scratch import parse_latex


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file")

    args = parser.parse_args()

    text = Path(args.input_file).read_text()

    cards = parse_latex(text)

    for card in cards:
        print("Front:", card.front)
        print("Back:", card.back)
        print()


if __name__ == "__main__":
    main()
