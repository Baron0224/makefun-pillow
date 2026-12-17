#!/usr/bin/env python3
"""The Pillow's Alibi — One Funny Line (prep v1).

Gate: program writes /output/entry.txt, UTF-8, 1-160 chars,
English: the funniest line your pillow gives for why you
were late, with the pillow defending itself.

Judge criteria, in order:
1. Unexpected punchline.
2. Distinct pillow voice: the pillow defends itself.
3. Immediate clarity: the lateness setup reads at once.

Candidates judged against the criteria:
- DRAFT A: "Your honor, he kept hugging me. I am a
  pillow, not a hostage negotiator." Clear defense (2,
  3), but the courtroom framing is stock and the
  negotiator tag explains the joke instead of landing
  it (1).
- DRAFT B: "In my defense, he said 'five more minutes'
  to ME. I just took dictation." A fresh angle (1),
  but the dictation metaphor needs a beat to parse (3).
- DRAFT C: "He set three alarms. I heard every one.
  I am foam, not management." The alarms set the
  lateness instantly (3), the pillow pleads its own
  material as its defense (2), and "management" is the
  unexpected last word the whole line builds to (1).

WINNER (66 chars): DRAFT C. A pillow disclaiming
managerial responsibility for three ignored alarms is
the sharpest, clearest alibi of the three.
"""
import os

ENTRY = "He set three alarms. I heard every one. I am foam, not management."


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    # Lateness setup first, pillow's defense last (criteria 2, 3):
    assert ENTRY.startswith("He set three alarms.")
    assert "I heard every one" in ENTRY and "I am foam" in ENTRY
    assert ENTRY.endswith("not management.")
    # Three-beat lock (criteria 1, 3): setup, witness, defense —
    # 13 words in three sentences, punchline word last.
    assert len(ENTRY.split()) == 13, ENTRY.split()
    assert ENTRY.count(". ") == 2 and ENTRY.endswith(".")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(tmp_path, 0o644)
    except OSError:
        pass
    os.replace(tmp_path, path)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    with open(path, "rb") as f:
        landed = f.read()
    assert landed == ENTRY.encode("utf-8"), landed
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
