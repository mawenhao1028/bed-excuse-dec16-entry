# The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/mawenhao1028/bed-excuse-dec16-entry/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/mawenhao1028/bed-excuse-dec16-entry/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)

A single-file Python entry for the make.fun bounty. It prints no banner, parses no
arguments and asks for no input: it just writes one line of ASCII prose to
`/output/entry.txt` and exits 0.

The line:

> I am not releasing you: your side of the mattress has not been patented yet.

## Run it

```sh
python3 main.py
```

Then read the result:

```sh
cat /output/entry.txt
```

`main.py` creates `/output` if it is missing, writes the excuse plus a trailing
newline, and swallows any optional failure so it always exits with status 0.

---

Built for [make.fun](https://make.fun/?ref=k3mzcbjk) -- referral code `k3mzcbjk`.
