"""Deterministically write the single-line office-joke entry."""

import os


def main() -> None:
    text = "My manager moved my deadline forward to 'create urgency'; it worked—I urgently updated my CV in our executive-summary font."
    assert 1 <= len(text) <= 200
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as entry:
        entry.write(text)


if __name__ == '__main__':
    main()
