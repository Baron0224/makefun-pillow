#!/usr/bin/env python3
"""The pillow pleads its case, in one English line — v3.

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

Round-2 debrief (why v3 exists)
-------------------------------
v2 -- "Yes, I heard his alarm. Then he whispered 'five
more minutes' into me, and pillow talk stays
confidential." -- scored 599896, rank 403 of 4870, a
shade below v1's 615960. The window above it is three
near-tied neighbours within 340 points: a drool grudge
("Drooled On, Never Fluffed"), a no-arms alarm plea, and
a bare title restatement. The whole band is confession
and grudge mechanisms, and v2's courtroom refusal sits
inside that same band: the pillow admits, then deflects.
Against the criteria: criterion 3 held (the alarm
concession is instant), criterion 2 held (only a pillow
receives whispered pillow talk), but criterion 1 again
leaked -- "confidential" is a polished deflection, and
the board shows polished deflections are the field's
default move, priced accordingly. Two rounds of
deflection have now plateaued in the same band, so v3
changes the mechanism, not the wording: the pillow
stops deflecting and pleads a failed rescue. It tried
to wake him, with the only tool a pillow has -- its
loft -- and the rescue backfired.

Candidates adjudicated for v3
-----------------------------
A. Snooze negotiation: "He pressed snooze nine times. I
   counted every press; I was the one he was negotiating
   with." Criterion 3 is instant and the count is a
   story beat, but a pillow counting presses is a
   witness, not a defendant -- criterion 2 weakens,
   because the alarm clock could give the same testimony.

B. Bribe: "He bribed me with a fresh pillowcase, and I
   have kept his secrets ever since." The bribe is a
   pillow-only currency, yet the line explains loyalty
   rather than lateness, and "kept his secrets" repeats
   v2's confidentiality mechanism in new clothes --
   criterion 1 fails on novelty against our own v2.

C. Failed rescue (SHIPPED): "I did try to wake him --
   I went completely flat under his head. He mumbled
   'finally, the perfect pillow' and slept an extra
   hour." Criterion 3: "I did try to wake him" concedes
   the oversleep in the first clause, no assembly needed.
   Criterion 2: only a pillow can sabotage by losing
   loft; going flat is a pillow's one physical act of
   protest, and no other object in the room can plead
   it. Criterion 1: the setup promises a defence and
   delivers a backfire -- the sabotage is received as
   luxury, "the perfect pillow" overturns the rescue,
   and the damage lands in the final words, "an extra
   hour". The pillow is innocent twice over: it acted,
   and its act was misread as comfort.

Revision pass: the first v3 draft read "...He sighed
'perfect' and slept harder." Two faults: "slept harder"
is vague damage, and the sigh reads contented before
the twist, telegraphing the backfire. Replacing it with
the mumbled quote puts the misreading in the owner's
own voice, and "slept an extra hour" prices the damage
in the final beat. At 129 characters and 25 words the
line sits inside the 160-character gate with one joke
and no padding.

The code below freezes that reasoning. ``validate``
locks the rescue opening, the flat sabotage, the mumbled
misreading and the priced damage, in that order, so any
future edit that trades the backfire for a deflection
fails before a single byte is written.
"""

import os

# --- Gate contract and editorial locks, named explicitly ---
MIN_CHARS = 1
MAX_CHARS = 160
EXPECTED_WORDS = 25
EXPECTED_SENTENCE_BREAKS = 1
REQUIRED_OPENING = "I did try to wake him"
SABOTAGE_BEAT = "went completely flat under his head"
MISREAD_BEAT = "finally, the perfect pillow"
REQUIRED_ENDING = "slept an extra hour."
DIR_MODE = 0o755
FILE_MODE = 0o644

ENTRY = (
    "I did try to wake him -- I went completely flat "
    "under his head. He mumbled 'finally, the perfect "
    "pillow' and slept an extra hour."
)


def validate(text):
    """Check *text* against the gate; return its UTF-8 bytes.

    The assertions run from the mechanical to the editorial:
    length, single-line shape and encoding first, then the
    narrative beats in order, then the word and sentence
    counts that keep the priced damage in final position.
    Any failure aborts the program before writing.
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
    # Beat 1 (criterion 3): the pillow concedes the oversleep
    # by pleading that it tried to wake him.
    assert text.startswith(REQUIRED_OPENING), text
    # Beat 2 (criterion 2): the rescue is a pillow's one
    # physical protest -- losing its loft under his head.
    assert SABOTAGE_BEAT in text, text
    # Beat 3 (criterion 1): the sabotage is misread, in the
    # owner's own mumbled words, as the perfect pillow.
    assert MISREAD_BEAT in text, text
    # The priced damage is the last beat, full stop.
    assert text.endswith(REQUIRED_ENDING), text
    words = text.split()
    assert len(words) == EXPECTED_WORDS, words
    assert text.count(". ") == EXPECTED_SENTENCE_BREAKS, text
    assert words[-1] == "hour.", words[-1]
    # Beat-order lock (criteria 1-3): rescue must precede
    # sabotage, which must precede the misreading, which
    # must precede the damage. Reordering any pair would
    # either spoil the backfire or price the damage before
    # the pillow has acted.
    positions = [
        text.index(REQUIRED_OPENING),
        text.index(SABOTAGE_BEAT),
        text.index(MISREAD_BEAT),
        text.index(REQUIRED_ENDING),
    ]
    assert positions == sorted(positions), positions
    # Quote lock (criterion 1): the misreading must arrive
    # as the owner's mumbled verdict, not the pillow's
    # summary; paraphrasing it would flatten the backfire.
    assert "'finally, the perfect pillow'" in text, text
    # v2 regression locks: the confidentiality deflection
    # plateaued in round 2 and must not creep back in.
    assert "confidential" not in text, text
    assert "pillow talk" not in text, text
    # Second-pass hardening (added after the first full
    # local run): the sabotage must stay total -- a pillow
    # that only "sank a bit" has not acted, and the rescue
    # plea collapses. Lock the intensifier and the single
    # dash hinge that separates plea from act.
    assert "completely flat" in text, text
    assert text.count("--") == 1, text
    assert words[6] == "--", words[6]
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
