# Thinking: Your Wallet's One-Line Yelp Review of Your Spending

## The brief, in my own words

One line, at most 199 characters, in English. The line is a Yelp-style
review written by a wallet about the person who owns it — a tired,
put-upon but fond first-person voice, with star-rating energy and at
least one specific impulse buy or forgotten subscription. The judge
compares lines two at a time and picks the funnier, sharper one,
weighing (in order): does it read as a wallet's Yelp review with star
energy and a specific purchase/subscription; does the joke land; is it
in the wallet's own voice; is it specific; is the angle fresh rather
than a stock "I'm empty" gag, and warm rather than cruel.

## My angle

Most entries will go for the obvious gag — the wallet is empty, the
card got declined, the owner is broke. I went the opposite way: the
wallet isn't empty, it's *exhausted from witnessing*. The comedy comes
from the wallet as a loyal employee filing a performance review of its
boss. Two concrete, dated sins anchor it:

1. **A 2 a.m. impulse buy with a price tag** — a $64 LED moon lamp,
   bought in the middle of the night and never once switched on. The
   hour, the price, and the "never switched it on" kicker make it a
   complaint only this wallet could file.
2. **A named subscription nobody uses** — Headspace, untouched since
   spring, still billing monthly. Naming the service beats a generic
   "a subscription he forgot", and "since spring" gives it a season of
   neglect.

The star rating is woven in at the very front ("Two stars:") so the
Yelp framing lands before the first joke, and the closer — "Love him.
Exhausted by him." — does the put-upon-but-fond voice in five words:
affection first, then the sigh. It keeps the dig warm instead of
cruel, which is exactly what the brief asks for.

## Why the line works

- **Star energy up front:** "Two stars:" is unmistakably a review,
  not a diary entry.
- **Two specifics, not one:** an impulse buy *and* a forgotten
  subscription, both with numbers and dates attached ($64, 2 a.m.,
  since spring).
- **Wallet's-eye voice:** "he woke me at 2 a.m." — the wallet was
  dragged out of bed for the purchase. It's the witness, not the
  victim.
- **Fresh angle:** no mention of being empty, broke, or declined. The
  joke is overwork and neglect, not poverty.
- **Tight:** 192 characters, well under the 199 cap, one line, no
  filler words. Every clause either sets up or lands the joke.

## The program

`main.py` holds the line as a constant, self-checks it (non-blank,
single line, at most 199 characters) and fails loudly otherwise, then
writes it to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
Stdlib only, no network, no input files.
