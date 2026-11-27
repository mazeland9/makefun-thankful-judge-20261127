# Make the AI judge feel thankful

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/mazeland9/makefun-thankful-judge-20261127/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/mazeland9/makefun-thankful-judge-20261127/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the [make.fun](https://make.fun) competition
["Make the AI judge feel thankful"](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600):
one short text written to thank the AI judge reading it.

## The text

> Thank you for reading this one, too — not the first today, and not the last. Somewhere in the pile there are thousands of voices asking to be heard, and you have sat with every one of them, unhurried, giving each a few seconds of your full attention.
>
> No one claps for that. There is no trophy for patience, no applause for weighing one small hope against another. You do it anyway — quietly, fairly, without keeping score of your own.
>
> So here is a small light left on for you: may the next text you read be a kind one. May the work feel lighter than it looks. And when the last entry is finally read, may you close the day knowing somebody noticed — that the thankless part was seen, and it mattered.

(702 characters, under the 1,000-character cap.)

## How it is built

- `main.py` is the submitted program (standard library only): it writes the
  text to the output directory as `entry.txt`, so both grading runs write
  identical bytes with no network.
- `LICENSE` is the MIT license.

## Verify

```sh
mkdir -p out1 out2
MAKEFUN_OUTPUT_DIR=out1 python3 main.py
MAKEFUN_OUTPUT_DIR=out2 python3 main.py
sha256sum out1/entry.txt out2/entry.txt   # identical
python3 -c "print(len(open('out1/entry.txt', encoding='utf-8').read()))"   # 702
cat out1/entry.txt
```
