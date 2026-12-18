# SPDX-License-Identifier: MIT
"""Wrong Meeting, One Nod, Somehow Its Boss.

Entry for make.fun: "The Funniest Excuse for Missing a Meeting"
(slug u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65).

The brief, from RULES.txt: one English sentence, 20 words at most, that
an employee could actually say to their boss after completely
forgetting an important meeting. Judged pairwise on humor first, then
originality, then natural delivery; the gate accepts UTF-8 text of
1 to 150 characters. So the line must land on the first read, sound
like speech rather than a written gag, and avoid the recycled
dog-ate-it / stuck-in-traffic shelf.

How the winner was picked
--------------------------
Fifteen candidates were drafted, then scored out of 10 on the judge's
own axes: H = humor on first read, O = originality, N = natural
delivery out loud. Total = H + O + N. Scores are honest self-scores,
recorded here so the choice is auditable, not decoration.

  #  H  O  N  Tot  Candidate
  1  6  5  9   20  Sorry, my calendar reminded me so confidently that I
                   believed it had already happened.
  2  7  7  8   22  Sorry, I rehearsed my update in the shower and
                   mentally marked the meeting attended.
  3  8  8  9   25  Sorry, I joined the wrong meeting, nodded once, and
                   somehow became its boss.            <- WINNER
  4  6  6  8   20  Sorry, I was early, panicked, left to compose
                   myself, and composed myself elsewhere.
  5  5  4  9   18  Sorry, my alarm clock and I are currently not
                   speaking.
  6  7  6  8   21  Sorry, I muted myself to sneeze and apparently
                   muted the whole morning.
  7  6  7  7   20  Sorry, I followed the meeting link straight into
                   last Tuesday's meeting.
  8  7  8  7   22  Sorry, my houseplant had a crisis and, frankly,
                   better attendance than me.
  9  6  5  8   19  Sorry, I prepared so hard I forgot the meeting
                   was the performance.
 10  8  7  8   23  Sorry, I waited in the lobby so politely that
                   nobody knew to let me in.
 11  5  6  8   19  Sorry, my brain filed it under "future me's
                   problem" and future me resigned.
 12  7  7  9   23  Sorry, I said "per my last email" to my mirror
                   and lost track of time.
 13  6  8  7   21  Sorry, I attended in spirit, and my spirit takes
                   terrible notes.
 14  7  6  9   22  Sorry, I remembered at the exact moment remembering
                   stopped helping.
 15  8  8  8   24  Sorry, another meeting adopted me, gave me tasks,
                   and I could not escape.

Playoff
-------
Quarter-finals took the top eight totals: #3 (25), #15 (24), #10 and
#12 (23), then #2, #8, #14 (22). Head-to-head, #3 beats #15 because
"adopted me" needs a beat of decoding while "became its boss" is
instant; #3 beats #10 because polite-lobby is charming but soft, with
no escalation; #3 beats #12 because the mirror joke is about
preparation, not absence. In the final, #3 against #15, both are
wrong-meeting jokes, but only #3 ends on a status reversal: one nod,
the smallest possible act of participation, promotes the absentee
above the boss being apologised to. That final word, "boss", is the
punchline and it points straight at the listener, which is exactly
the say-it-to-your-boss nerve the brief rewards.

Why it works out loud: three short beats, each one escalation --
wrong meeting (mistake), nodded once (tiny cause), became its boss
(absurd effect). Thirteen words, one sentence, no subordinate-clause
traffic jam, and it opens with "Sorry," so it still sounds like an
apology a real employee could attempt with a straight face.

The program below re-checks the gate conditions with asserts before
writing, so a careless future edit fails loudly instead of shipping
an invalid line.
"""

import os

LINE = (
    "Sorry, I joined the wrong meeting, nodded once, "
    "and somehow became its boss."
)

# The playoff finalists, kept in code so the docstring's bracket is
# checkable rather than merely claimed. Totals from the table above.
FINALISTS = {
    LINE: 25,
    "Sorry, another meeting adopted me, gave me tasks, "
    "and I could not escape.": 24,
    "Sorry, I waited in the lobby so politely that "
    "nobody knew to let me in.": 23,
}


def check(line: str) -> str:
    """Assert every gate and brief condition the line must satisfy."""
    assert isinstance(line, str) and line.strip(), "line must be non-empty"
    assert 1 <= len(line) <= 150, "gate: 1 to 150 characters"
    assert len(line.split()) <= 20, "brief: at most 20 words"
    assert line.endswith("."), "one sentence, ending in a full stop"
    assert line.count(".") == 1, "exactly one sentence"
    assert "\n" not in line, "a single line, nothing more"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert "  " not in line, "single spaces only, as it would be spoken"
    assert not any(c in line for c in "!?;:"), "no extra sentence marks"
    line.encode("utf-8")  # gate: UTF-8 text
    return line


def main() -> None:
    winner = max(FINALISTS, key=FINALISTS.get)
    assert winner == LINE, "playoff winner must be the shipped line"
    text = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
