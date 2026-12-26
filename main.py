"""Write the make.fun battery one-liner to /output/entry.txt."""
import os

TEXT = 'I saw your 2 a.m. drafts. Dying at 12% was the kindest thing I could do for both of us.'
assert 1 <= len(TEXT) <= 140

OUT_DIR = '/output'
OUT_FILE = OUT_DIR + '/entry.txt'


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, 'w', encoding='utf-8', newline='') as f:
        f.write(TEXT)


if __name__ == '__main__':
    main()
