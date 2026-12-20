"""Mom Just Learned to Text: The One-Liner.

The entry is the text itself, not a description of a mom texting.

Candidate tournament (specificity / surprise / freshness, each 1-5):
1. Read receipts as evidence: "I can see it says Seen 7:42. So you can
   read. Your sister replied at 7:43 and she lives in Ohio."  5/4/4
2. Reply to the carrier welcome text: "Thank you for welcoming me,
   T-Mobile. Do you know if my son is eating? He never answers me."
   4/5/5, strong, but the joke needs the reader to supply who got it.
3. Formal summons to the next room: "To the boy in the next room: your
   mother requests you in the kitchen. It is official now, in writing."
   4/4/4
4. Dictated punctuation: "Dinner at six comma bring bread period
   exclamation point. Why did it write all that. Six. Bread."  5/4/3,
   a known voice-to-text joke.
5. Printed archive: "Do not delete this. I printed the last three and
   your father filed them under important, next to the taxes."  5/4/4
6. Location pin from the couch: "I sent my location. It is the couch.
   The remote is under me and I am not standing up for it."  5/4/4
7. Screenshot of her own text: "I took a photo of this message so I do
   not lose it. Sending both. Keep both copies."  4/3/3
8. Letter with a date: "Dear Daniel, Sunday, from the kitchen. I am
   texting now. Please write back on this same paper."  4/3/3
9. Answering machine habits: "Beep. Mum here. Beep. Dinner Sunday.
   Beep. How do I stop beeping."  3/4/4
10. Per-word cost panic: "Does this cost per word? Then come Sunday
    bring laundry soup is made bye."  4/3/3

Winner: candidate 1. Runner-up: candidate 2, fresher, but it reads as
a text to a phone company, so the family power shift lands slower.
Candidate 1 has a concrete timestamp, a second timestamp one minute
later, and the reversal that learning one feature (Seen) instantly
turns mom into the person holding evidence.

Maximize cycle 1, weaknesses in the winner as drafted:
- "I can see it says" wastes words before the evidence appears.
- No sign that mom just learned this. She should announce herself,
  the way new texters do, even though the phone already names her.
- "So you can read" is the laugh, so CAN deserves the caps fumble.
- Ohio is doing the distance work but nothing says she will keep
  using this. A closing threat would give the line a second turn.
- The sister beat needs to stay one minute apart. That gap is the
  specific detail, so any rewrite protects 7:42 and 7:43.

Maximize cycle 2, applying those fixes:
- Open with "It's Mum." Two words, and the reader knows she is new
  at this because she introduces herself to her own child.
- Cut "I can see it says" down to "It says Seen 7:42" so the
  evidence lands in the second breath.
- Caps on CAN only. One fumbled emphasis reads like a real mom.
  Caps everywhere would read like a cartoon.
- "replied at 7:43 from Ohio" keeps the one-minute gap and the
  distance in fewer words than "and she lives in Ohio".
- Close with "I will be checking this now." The formal phrasing is
  the power reversal. She learned one feature and it is already a
  monitoring regime. A shorter "I check this now" sounded like a
  typo instead of a threat, so the longer form stays.

Maximize cycle 3, checking the cycle 2 line word by word:
- "Seen" keeps the capital S because that is how the phone shows
  it, which sells that she is quoting the screen at him.
- Dropping "will be" saves 8 characters and loses the menace.
- Adding a sign-off or an emoji would repeat a flooded move and
  soften the closing threat.
- Ohio over a vaguer "far away" because a named place is funnier
  and the sister still beat him by a minute from another state.
- Nothing left worth changing. Every word either sets the scene,
  quotes the evidence, escalates, or threatens.

Final line reasoning: scene first (new texter announces herself),
evidence second (Seen 7:42), accusation third (you CAN read),
escalation fourth (sister, 7:43, Ohio), reversal last (she will
be checking). Five beats, one text, 113 characters.
"""

import os

LINE = (
    "It's Mum. It says Seen 7:42, so you CAN read. "
    "Your sister replied at 7:43 from Ohio. "
    "I will be checking this now."
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(os.getcwd(), "output"))

    for folder in targets:
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE)
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
    print(LINE)
    print(len(LINE))
