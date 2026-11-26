"""Name the Robot Band -- make.fun one-liner entry.

The band is Ctrl+Alt+Defeat, a trio of robots whose whole act is the
IT support desk: they only know one move, and it is the move every
frustrated user has heard a thousand times. The name itself is the
first joke -- a keyboard shortcut twisted into a surrender -- and it
sounds like a band you would actually see on a poster, which is half
the brief: a name you would repeat to a friend.

The hit single is the second laugh and it fits the band exactly: the
support-desk catchphrase "Have you tried turning me off and on
again?" becomes a love song, or a breakup song, from a robot that
cannot solve its own feelings any better than it solves your printer.
The joke lands on the first read, needs no setup beyond the band
name, and every word earns its place -- the band, the shortcut, and
the one line of tech support everyone already knows by heart.
"""

import os

# The entry: a robot band named after the one keyboard shortcut every
# robot knows, and its hit single -- the tech-support question that
# doubles as a robot's plea for a fresh start.
LINE = "Band: Ctrl+Alt+Defeat - hit single: 'Have You Tried Turning Me Off and On Again?'"


def validate(text):
    """Check that a candidate entry line meets the competition rules.

    Raises ValueError unless ``text`` is a non-blank single-line ASCII
    string of 1 to 200 characters, with no leading or trailing space
    and no double spaces.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not text.isascii():
        raise ValueError("entry must be ASCII only")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        raise ValueError("entry must be valid UTF-8 text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
