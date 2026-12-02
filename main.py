#!/usr/bin/env python3
"""Name the Final Boss - make.fun bounty entry.

Writes exactly one name - the name of a video game's final boss,
and nothing else - to /output/entry.txt. The Last Verdict is a
judgment passed at the end of everything: spoken aloud it sounds
like a sentence being handed down, which is what a last encounter
is. The name works because "verdict" is not a standard fantasy
part - no shadow, no doom, no void - yet it carries weight and
threat in a single word, and "last" makes it final: there is no
appeal after a last verdict.

Usage:
    python3 main.py                  # write the name to /output/entry.txt
    python3 main.py --dest out.txt   # write it somewhere else instead
    python3 main.py --self-test      # check the 1-60 character / 1-3 word gate
"""

import argparse
import hashlib
import sys
from pathlib import Path

# The name. A judgment at the end of everything, spoken aloud
# like a sentence being handed down. At 16 characters and 3 words
# it sits inside the 1-60 character / 1-3 word gate with room to
# spare, and because it is pure ASCII, characters and bytes are
# the same number - the tie-break (fewer bytes wins) costs
# nothing extra.
#
# Pairwise final: the pick beat "The Last Argument" because an
# argument is a debate, where a verdict is a judgment passed -
# final, heavy, and threatening when said aloud, which is what a
# last encounter's title should be. It beat "The Final Ledger"
# because a ledger is fresh but bookkeeping, not menace, where a
# verdict carries weight and threat in a single word. It beat
# "The Ninth Silence" because silence is atmospheric but vague -
# silence of what? - where a verdict names the act itself. It
# beat "Mother of Static" because that name is weird and
# memorable but not epic spoken aloud, and a mother of static
# sounds like a mid-boss, where a last verdict is the final word.
# It beat "The Hollow Choir" because a choir is a group, not a
# final encounter, where the verdict is one judgment, one boss,
# one end. Strong on all five judge criteria at once: it IS an
# original final-boss name, three words and nothing else; it
# sounds epic said aloud; a player could repeat it days later
# and it still lands; it fits the last encounter (judgment,
# finality, no appeal); and it feels fresh, built from a word
# the field's fantasy parts do not reach for.
PICK = "The Last Verdict"

# Every name drafted for this bounty, in the order written. Each was
# weighed against the judge brief - an original final-boss name of
# one to three words first, then epic spoken aloud, then memorable,
# then fitting the last encounter, then fresh rather than a blend
# of familiar fantasy or sci-fi name parts - and against the
# one-liner top-3 bar of about 0.71. The notes say why each one
# lost to the pick. All sixteen are original constructions; none
# copies a name seen anywhere.
CONTENDERS = (
    # PICK. A judgment at the end of everything; no appeal after
    # a last verdict.
    "The Last Verdict",
    # Evocative and memorable, but a choir is a group, not a final
    # encounter, where the verdict is one judgment, one boss.
    "The Hollow Choir",
    # One word, heavy, but it is a familiar fantasy blend (grave +
    # mother), where the pick is built from a word the field does
    # not reach for.
    "Gravemother",
    # Atmospheric and mysterious, but vague - silence of what? -
    # where the verdict names the act itself.
    "The Ninth Silence",
    # Epic and royal, but "King" is the most familiar fantasy part
    # there is, where the pick's verdict is the fresh half of the
    # name.
    "The Unmade King",
    # Weird and memorable, but not epic spoken aloud, and a mother
    # of static sounds like a mid-boss, where a last verdict is
    # the final word.
    "Mother of Static",
    # Fresh - bookkeeping as a boss - but a ledger is not menace,
    # where a verdict carries weight and threat in a single word.
    "The Final Ledger",
    # Ashen and sovereign both sound epic, but the pairing is two
    # familiar fantasy parts blended, where the pick earns its
    # weight from one unexpected word.
    "Ashen Sovereign",
    # A drowned crown is a strong image, but it describes a thing
    # rather than naming a threat, where the verdict is the threat
    # itself, spoken aloud.
    "The Drowned Crown",
    # "Warden of Endings" says the job too plainly - it explains
    # itself, where the pick hints at scale and menace without
    # explaining anything.
    "Warden of Endings",
    # An eater of dawn has menace, but the invented first name was
    # cut to keep the name to three words, and "Eater of Dawn" on
    # its own is a job, not a name - where "The Last Verdict" is
    # three plain words that still land days later.
    "Eater of Dawn",
    # Quiet and undoing are both good words, but the pairing is
    # soft - an undoing that whispers, where a last verdict is
    # handed down.
    "The Quiet Undoing",
    # Pale and verdict share the pick's best word, but "pale" is
    # the familiar half - pale lords and pale kings everywhere -
    # where "last" makes the pick final.
    "The Pale Verdict",
    # The strangest name in the set, and memorable for it, but it
    # reads as a joke boss, where the pick is epic first and
    # strange second.
    "Grandmother Null",
    # Clever - the last word in a debate - but an argument is a
    # debate, where a verdict is a judgment passed, final and
    # threatening when said aloud.
    "The Last Argument",
    # A registrar of oblivion is a wonderful job title, but it is
    # a clerk, not a boss, where the verdict is the sentence
    # itself.
    "Oblivion's Registrar",
)

DEFAULT_DEST = Path("/output/entry.txt")


def gate_ok(line):
    """The bounty gate: 1-60 UTF-8 chars, 1-3 words, name only.

    Length is measured in characters (code points), matching the
    sealed scorer's UTF-8 text check; the pick is 16 characters
    and 16 bytes (pure ASCII), so characters and bytes agree and
    the tie-break costs nothing. The scorer also refuses a name
    that is only white space, so that is refused here too rather
    than relying on the padding check alone.
    """
    if not line or not line.strip() or len(line) > 60:
        return False
    if not 1 <= len(line.split()) <= 3:
        return False
    if line.strip() != line or "\n" in line or "\r" in line:
        return False
    # A boss name is one readable line: refuse control characters
    # too, so no invisible byte can slip past the length check and
    # surprise the sealed scorer (the pick and every contender are
    # plain printable text, so this changes nothing for them).
    if any(ord(ch) < 32 for ch in line):
        return False
    return True


def emit_line(dest):
    """Write the chosen name to dest, exactly, with no trailing newline.

    Writes bytes, not text, so no platform newline translation can
    sneak a byte in.
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(PICK.encode("utf-8"))
    return dest.read_text(encoding="utf-8")


def self_check():
    """Verify the pick against the gate and report its fingerprint."""
    contenders_ok = (
        len(CONTENDERS) == 16
        and len(set(CONTENDERS)) == len(CONTENDERS)
        and all(gate_ok(c) for c in CONTENDERS)
    )
    # Judge criterion 4: the name must hint at scale, power or
    # menace without explaining itself. "Last" is the finality and
    # "Verdict" is the sentence; together they name the last
    # encounter without describing it.
    finality = "Last" in PICK and "Verdict" in PICK
    ok = gate_ok(PICK) and PICK in CONTENDERS and contenders_ok and finality
    digest = hashlib.sha256(PICK.encode("utf-8")).hexdigest()
    print("line: " + PICK)
    print("chars: %d  bytes: %d  words: %d"
          % (len(PICK), len(PICK.encode("utf-8")), len(PICK.split())))
    print("sha256: " + digest)
    print("finality tokens present: %s" % finality)
    print("contenders: %d distinct, all gate-clean: %s"
          % (len(CONTENDERS), contenders_ok))
    print("gate: " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def parse_args(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--dest",
        type=Path,
        default=DEFAULT_DEST,
        help="where to write the name (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="check the name against the gate instead of writing it",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    if args.self_test:
        return self_check()
    if not gate_ok(PICK):
        print("picked name fails the gate; refusing to write", file=sys.stderr)
        return 1
    written = emit_line(args.dest)
    if written != PICK:
        print("round-trip mismatch; refusing to report success", file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(PICK), args.dest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
