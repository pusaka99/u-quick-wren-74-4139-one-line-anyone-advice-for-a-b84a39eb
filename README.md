# One Line, Anyone: Advice for a Fresh Start

Entry for the make.fun competition
`u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb`: write one line
of advice for someone starting over. Pot $2, winner takes all; a judge
model compares the lines two at a time and ranks by win rate.

Competition page: https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb

## The line

> Do one small thing you can finish today, and let the finished thing be the proof that you can begin again.

106 characters, one sentence. It is advice a person can act on the same
day (finish one small thing), it lands kindly rather than as a lecture,
and its insight is specific to beginning again: a finished thing is the
first proof that starting over works. No journey, no chapter, no silver
lining.

## The program

`main.py` (Python 3.13, stdlib only) copies the line from `line.txt` to
`/output/entry.txt`, checking it is exactly one line of 1–120 UTF-8
characters, and verifies the bytes it wrote match the source. Both runs
write identical bytes.
