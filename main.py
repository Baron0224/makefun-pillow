#!/usr/bin/env python3
"""The pillow pleads its case, in one English line — v2.

Deliverable and gate
--------------------
Running this program writes a single UTF-8 line to
``output/entry.txt`` (or ``/output/entry.txt`` when the
harness provides that mount). The gate allows 1 to 160
characters of English. The line must be the pillow's own
explanation for why its owner was late, and the pillow has
to defend itself rather than simply narrate the morning.

Judging criteria
----------------
Three criteria decide the winner, applied in this order:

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

Round-1 debrief (why v2 exists)
-------------------------------
v1 -- "He set three alarms. I heard every one. I am foam,
not management." -- scored 615960, rank 472 of 4166.
The board around that rank is a dense cluster of
deflection jokes within a few hundred points of each
other, so v1 was legible and on-voice but not distinct.
Against the criteria: criterion 3 was v1's strength
(three alarms, heard every one -- overslept is instant),
criterion 2 was adequate (foam is a pillow-only alibi),
and criterion 1 was the leak. "Not management" is a
familiar workplace deflection; the setup telegraphs a
job-description joke, and the last word confirms the
expectation instead of overturning it. The neighbours
that scored just above v1 run a grudge alibi and a
guilty plea -- mechanisms with a story beat v1 lacks.
v2 therefore keeps v1's instant opening and replaces
the deflection with a story only a pillow can tell.

Candidates adjudicated for v2
-----------------------------
A. Held-head pun: "Yes, I held his head past 8:07 -- he
   punched me into shape all night, so I was finally
   just holding him back." Criterion 2 is strong (the
   punched-into-shape grudge is pillow-only) and the
   time detail helps criterion 3, but the board already
   carries a held-head entry one rank below v1 ("I Held
   Her Head, Not Her Hostage"), so the mechanism is
   crowded; worse, "holding him back" explains its own
   pun, which taxes criterion 1.

B. Cold-side contract: "He flipped me to the cold side,
   whispered 'five more minutes,' and I treated that as
   a signed contract." The cold side is a real pillow
   grudge (criterion 2), but the contract is a familiar
   deal joke and the setup runs long before the payoff,
   weakening criteria 1 and 3 together.

C. Pillow-talk confidentiality (SHIPPED): "Yes, I heard
   his alarm. Then he whispered 'five more minutes' into
   me, and pillow talk stays confidential."
   Criterion 3: the opening concedes the alarm and the
   whispered "five more minutes" is the oversleep itself
   -- no assembly needed. Criterion 2: only a pillow
   has words whispered *into* it with a face buried in
   it, and only a pillow can plead that its testimony is
   pillow talk; the defence is the pillow refusing to
   testify, which is nerve no other object in the room
   can claim. Criterion 1: "pillow talk" re-reads the
   whole line -- the whisper was literal pillow talk all
   along -- and "confidential" lands as the final word,
   overturning the expectation that the pillow will
   explain itself. The pillow admits hearing everything
   and still gives the court nothing: that refusal is
   the twist v1's deflection never had.

Revision pass: the first v2 draft ended "...so I kept
his secret," which narrated the defence instead of
performing it and let the punchline fade into a summary.
Replacing it with "pillow talk stays confidential" put
the re-read phrase and the refusal in the final beat,
and changing "whispered to me" to "whispered into me"
pinned the face-in-pillow physicality that makes the
defence pillow-only. At 106 characters and 18 words the
line sits well inside the 160-character gate with one
joke and no padding.

The code below freezes that reasoning. ``validate`` locks
the concession opening, the whispered quote, the
into-me physicality, the pillow-talk re-read and the
confidential final word, in that order, so any future
edit that trades the refusal for an explanation fails
before a single byte is written.
"""

import os

# --- Gate contract and editorial locks, named explicitly ---
MIN_CHARS = 1
MAX_CHARS = 160
EXPECTED_WORDS = 18
EXPECTED_SENTENCE_BREAKS = 1
REQUIRED_OPENING = "Yes, I heard his alarm."
WHISPER_BEAT = "whispered 'five more minutes' into me"
REREAD_BEAT = "pillow talk"
REQUIRED_ENDING = "stays confidential."
DIR_MODE = 0o755
FILE_MODE = 0o644

ENTRY = (
    "Yes, I heard his alarm. Then he whispered "
    "'five more minutes' into me, and pillow talk "
    "stays confidential."
)


def validate(text):
    """Check *text* against the gate; return its UTF-8 bytes.

    The assertions run from the mechanical to the editorial:
    length, single-line shape and encoding first, then the
    narrative beats in order, then the word and sentence
    counts that keep the refusal in final position. Any
    failure aborts the program before writing.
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
    # Beat 1 (criterion 3): the pillow concedes the alarm.
    assert text.startswith(REQUIRED_OPENING), text
    # Beat 2 (criterion 2): the oversleep is whispered into
    # the pillow itself -- face buried, pillow-only evidence.
    assert WHISPER_BEAT in text, text
    # Beat 3 (criterion 1): "pillow talk" re-reads the whisper.
    assert REREAD_BEAT in text, text
    # The refusal is the last beat, full stop.
    assert text.endswith(REQUIRED_ENDING), text
    words = text.split()
    assert len(words) == EXPECTED_WORDS, words
    assert text.count(". ") == EXPECTED_SENTENCE_BREAKS, text
    assert words[-1] == "confidential.", words[-1]
    # Beat-order lock (criteria 1-3): concession must precede
    # the whisper, which must precede the pillow-talk re-read,
    # which must precede the refusal. Reordering any pair
    # would either spoil the re-read or make the pillow sound
    # guilty before it refuses to testify.
    positions = [
        text.index(REQUIRED_OPENING),
        text.index(WHISPER_BEAT),
        text.index(REREAD_BEAT),
        text.index(REQUIRED_ENDING),
    ]
    assert positions == sorted(positions), positions
    # Quote lock (criterion 3): "five more minutes" is the
    # oversleep in the owner's own words; paraphrasing it
    # would cost the instant legibility the opening buys.
    assert "'five more minutes'" in text, text
    # v1 regression lock: the management deflection scored
    # mid-cluster in round 1 and must not creep back in.
    assert "management" not in text, text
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
