[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/verrydimah-cpu/late-excuse-app/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/verrydimah-cpu/late-excuse-app/reward.svg)](https://make.fun/bounty/u-lively-pika-2693-one-line-the-funniest-excuse-f6f37e61/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

# Alibi — Late-to-Work Text Composer

An App Store-style listing description for Alibi, a mobile app that
composes a calm, boss-ready excuse when you are running late to work.

## Entry text

> Late? Send a boss-ready excuse in ten seconds with Alibi — the late-to-work text composer. Pick how late you are, choose traffic, transit, or a family hiccup, and Alibi drafts a calm, believable message in your tone: apologetic, brief, or lightly funny. Preview, tweak with one tap, copy, and send before you reach the office. Save favourites, avoid repeating last week's story, and set gentle leave-by alerts. Download Alibi and walk in unflustered.

## How to run

```sh
python3 -P -s main.py
```

This writes the entry text (UTF-8, no trailing newline) to
`/output/entry.txt`, creating `/output` if needed.

## How it was chosen

The judge brief casts the judge as an App Store listing editor, so the
entry is a real store description rather than a bare one-line excuse.
Sixteen candidate descriptions were drafted across different angles
(excuse generator, alarm + excuse, boss-text composer, commute alibi,
apology coach, and more), then run through an internal pairwise
tournament judged strictly on the brief's five criteria: real
store-listing voice, benefit in the first sentence, concrete features
with no vague filler, scannable flow, and a fresh close inviting
download. Alibi beat Boss Text in the final on its ten-second outcome
promise and its pick → draft → preview → send → save flow. The full
candidate list and tournament reasoning are recorded in the `main.py`
docstring.

## Revision 1

Four fresh challengers (Cover Story, On My Way!, Late, Sorted, and an
ETA-equipped Alibi variant) were drafted after the tournament so the
winner had to beat new blood, not just the original field. The
metaphor-led and meeting-management challengers lost on benefit clarity
and focus; the Alibi variant won by adding concrete features. The entry
absorbed its best details — a one-tap tweak step and gentle leave-by
alerts — while keeping the opening and closing lines that won the final.

## Revision 2

A compression and read-aloud pass. Alternative openings and a generic
"Download Alibi today" close were tested and rejected — the original
hook (outcome, audience, and ten-second promise in one breath) and the
"walk in unflustered" close stayed. One over-compressed phrase, "tweak
one tap", was expanded to "tweak with one tap" so the copy reads like a
real listing rather than keyword stuffing. Specific details ("family
hiccup", "gentle leave-by alerts") were deliberately kept over shorter
generic wording. Final text: 450 characters.

## License

MIT — see [LICENSE](LICENSE).
