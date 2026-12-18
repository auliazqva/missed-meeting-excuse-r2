# Wrong Meeting, One Nod, Somehow Its Boss

[![make.fun bounty](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/auliazqva/missed-meeting-excuse-r2/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/auliazqva/missed-meeting-excuse-r2/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

Entry for the make.fun bounty
[The Funniest Excuse for Missing a Meeting](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65):
one English sentence, 20 words at most, that an employee could
actually say to their boss after completely forgetting an important
meeting.

## The line

> Sorry, I joined the wrong meeting, nodded once, and somehow became its boss.

Thirteen words, one sentence. Three beats, each an escalation: the
mistake (wrong meeting), the tiniest possible cause (nodded once),
and the absurd effect (became its boss) — with the punchline landing
on the very person being apologised to.

## How it was chosen

Fifteen candidate excuses were drafted and scored on the judge's own
axes — humor on first read, originality, natural delivery — then run
through a playoff. The full scored table and bracket are recorded in
the docstring of `main.py`, so the choice is auditable rather than
asserted. The runner-up ("another meeting adopted me…") lost because
it needs a beat of decoding; the winner lands instantly and sounds
like something a real employee could attempt with a straight face.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` asserts the gate conditions (1–150 characters, at most 20
words, exactly one sentence, UTF-8) before writing the line to
`/output/entry.txt`, so a careless edit fails loudly instead of
shipping an invalid entry. No dependencies, no network, no secrets:
everything the entry runs is in this repository.

## License

MIT — see [LICENSE](LICENSE).
