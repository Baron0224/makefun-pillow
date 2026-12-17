#!/usr/bin/env python3
"""The pillow pleads its case, in one English line.

Deliverable and gate
--------------------
Running this program writes a single UTF-8 line to
``output/entry.txt`` (or ``/output/entry.txt`` when the
harness provides that mount). The gate allows 1 to 160
characters of English. The line must be the pillow's own
explanation for why its owner was late, and the pillow has
to defend itself rather than simply narrate the morning.

Judging criteria and how the drafts fared
-----------------------------------------
Three criteria decided the winner, applied in this order:

1. Surprise in the punchline. The last beat should be a
   word or idea the setup did not telegraph, so the line
   rewards a full read instead of fading after its premise.
2. A defence only a pillow could give. First-person
   self-exoneration grounded in what a pillow *is* -- soft,
   passive, present for every alarm -- beats generic
   excuses that any household object could recite.
3. Instant legibility of the lateness. A reader should
   grasp "he overslept" from the opening clause alone,
   with no backtracking to assemble the scene.

Draft A put the pillow in a courtroom, protesting that it
was hugged and was not a hostage negotiator. The defence
is explicit (criterion 2) and the scene is clear
(criterion 3), but the courtroom frame is stock scenery
and the negotiator comparison explains its own joke,
which costs it criterion 1.

Draft B had the pillow claim it merely took dictation when
told "five more minutes". The angle is fresh, so criterion
1 is partly met, yet the dictation metaphor needs a mental
beat to resolve -- who dictated what to whom -- and that
pause weakens criterion 3 for a line meant to land at once.

Draft C, the submitted line, spends its first sentence on
pure setup: three alarms were set. The second sentence
makes the pillow an eyewitness ("I heard every one"),
which satisfies criterion 3 and quietly establishes that
the pillow was awake while its owner was not. The third
sentence delivers the defence from the pillow's material
identity -- "I am foam" (criterion 2) -- and then pivots
to the unexpected final word, "management" (criterion 1):
the pillow is not denying the lateness, it is denying
that waking anyone was ever within its job description.
At 66 characters and 13 words the entry sits far below
the 160-character ceiling, is English-only, and keeps the
three beats in setup-witness-defence order, so the gate
risk is nil and the laugh is structural rather than
decorative.

The code below freezes that reasoning. ``validate`` locks
the opening setup, the witness beat, the foam defence, the
closing word, and the three-sentence shape, so any future
edit that trades the management punchline for a softer
ending fails before a single byte is written.
"""

import os

# --- Gate contract and editorial locks, named explicitly ---
MIN_CHARS = 1
MAX_CHARS = 160
EXPECTED_WORDS = 13
EXPECTED_SENTENCE_BREAKS = 2
REQUIRED_OPENING = "He set three alarms."
WITNESS_BEAT = "I heard every one"
DEFENCE_BEAT = "I am foam"
REQUIRED_ENDING = "not management."
DIR_MODE = 0o755
FILE_MODE = 0o644

ENTRY = "He set three alarms. I heard every one. I am foam, not management."


def validate(text):
    """Check *text* against the gate; return its UTF-8 bytes.

    The assertions run from the mechanical to the editorial:
    length, single-line shape and encoding first, then the
    three narrative beats in order, then the word and
    sentence counts that keep the punchline in final
    position. Any failure aborts the program before writing.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    size = len(text)
    assert MIN_CHARS <= size <= MAX_CHARS, size
    assert "\n" not in text and "\r" not in text, repr(text)
    assert text == text.strip() and text.strip(), repr(text)
    payload = text.encode("utf-8")
    assert payload.decode("utf-8") == text
    # English-only lock: every character stays in ASCII range.
    assert text.isascii(), text
    # Beat 1 (criterion 3): the lateness setup opens the line.
    assert text.startswith(REQUIRED_OPENING), text
    # Beat 2: the pillow testifies that it heard the alarms.
    assert WITNESS_BEAT in text, text
    # Beat 3 (criterion 2): the defence is the pillow's material.
    assert DEFENCE_BEAT in text, text
    # Criterion 1: "management" is the last word, full stop.
    assert text.endswith(REQUIRED_ENDING), text
    words = text.split()
    assert len(words) == EXPECTED_WORDS, words
    assert text.count(". ") == EXPECTED_SENTENCE_BREAKS, text
    assert words[-1] == "management.", words[-1]
    # Beat-order lock (criteria 1-3): setup must precede the
    # witness statement, which must precede the foam defence,
    # which must precede the management disclaimer. Reordering
    # any pair would either spoil the surprise or make the
    # pillow sound guilty before it pleads.
    positions = [
        text.index(REQUIRED_OPENING),
        text.index(WITNESS_BEAT),
        text.index(DEFENCE_BEAT),
        text.index(REQUIRED_ENDING),
    ]
    assert positions == sorted(positions), positions
    # Alarm-count lock (criterion 3): "three" is load-bearing
    # -- one alarm is an accident, three ignored alarms are
    # a pattern the pillow can reasonably disown.
    assert "three alarms" in text, text
    return payload


def _chmod_quietly(path, mode):
    """Apply *mode* if permitted; never mask a content error.

    Directories are tightened to 0755 and the entry file to
    0644 as the submission contract requires, but a sandbox
    that refuses chmod should still get a correct entry, so
    OS errors are absorbed here and nowhere else.
    """
    try:
        os.chmod(path, mode)
    except OSError:
        pass


def write_entry(payload):
    """Persist *payload* atomically and re-validate from disk.

    The payload is written to a temporary sibling, given its
    final permissions, and renamed over ``entry.txt`` so the
    destination is never seen half-written. Reading the
    result back and running ``validate`` on the decoded
    text proves the scorer will receive exactly the line
    that passed validation in memory.
    """
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    _chmod_quietly(out_dir, DIR_MODE)
    final_path = os.path.join(out_dir, "entry.txt")
    tmp_path = final_path + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(payload)
    _chmod_quietly(tmp_path, FILE_MODE)
    os.replace(tmp_path, final_path)
    _chmod_quietly(final_path, FILE_MODE)
    with open(final_path, "rb") as handle:
        landed = handle.read()
    assert landed == payload, landed
    validate(landed.decode("utf-8"))
    return final_path


def main():
    payload = validate(ENTRY)
    written_to = write_entry(payload)
    print(f"wrote {written_to} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
