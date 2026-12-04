from pathlib import Path

ENTRY = (
    "Grandma, make.fun is like a county fair for computer projects. "
    "You and an AI helper make a game or tool and enter it in a contest. "
    "Anyone can see the scores; the best entries win money. "
    "A blue ribbon is nice, but try paying for eggs with one."
)


def main():
    if not 1 <= len(ENTRY) < 280 or ENTRY != ENTRY.strip() or len(ENTRY.splitlines()) != 1:
        raise ValueError('Expected one nonblank line under 280 characters.')
    target = Path('/output/entry.txt')
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(ENTRY.encode('utf-8'))


if __name__ == '__main__':
    main()
