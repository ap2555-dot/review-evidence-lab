# How many reviews did the model actually see?

While building Lore I found that two accurate numbers could tell very different stories. One run saved **63,931 reviews** across five games. The model received **200 selected examples**.

This is a small, independent reproduction of the sample accounting plus a set of quote checks. It uses five anonymous archive sizes and invented review text. No customer documents, original reviews, production code or model access are required.

## Reproduce it

Use Python 3.10 or newer. Everything runs in the standard library.

```sh
python3 evidence.py
python3 evidence.py --cap 500
python3 -m unittest -v
```

| Game | Saved | Selected at 40 | Share of examples | Archive covered |
| --- | ---: | ---: | ---: | ---: |
| A | 1,395 | 40 | 20% | 2.87% |
| B | 4,665 | 40 | 20% | 0.86% |
| C | 37,800 | 40 | 20% | 0.11% |
| D | 210 | 40 | 20% | 19.05% |
| E | 19,861 | 40 | 20% | 0.20% |

A per-game cap keeps a large title from drowning out smaller ones. At 500 per title the smallest game runs out of reviews. The total becomes 2,210 and that game contributes 9.5% of the examples. Only the 40-example setting describes the original run. This calculation models sample size, not which reviews were chosen.

## What I would let a report say

A quote about a slow lobby can support “we saw complaints about joining.” It can't tell us what fraction of all players had trouble. Selection across dates and ratings changes the mix, and even complete store reviews would leave out players who never posted one.

The second example checks the store, game, review ID and exact excerpt. A second excerpt from the same source doesn't count as another independent player report. Even different review IDs may come from the same person. A literal match can also be misleading when the sentence around it changes the meaning.

## Next experiment

Give two reviewers the full source and a claim, hide the rating, and ask each to mark supported, contradicted or unclear. Compare a negative-only selection against a mixed-rating selection at the same budget, then inspect disagreements. This is a proposed study. The tests here check bookkeeping and source matching only.
