# Review Evidence Lab

I study how the evidence supplied to an AI system affects the claims a reader can check. This independent Python exercise uses three fictional cafés and invented reviews. It runs locally with the standard library, without model calls or external data.

[Try the interactive example](https://ap2555-dot.github.io/#sampling) or run it with Python 3.10 or later.

```sh
python3 evidence.py
python3 evidence.py --cap 48
python3 -m unittest -v
```

## Who gets heard?

When the smallest café has contributed every review it can, raising the cap gives the other two cafés more space. The smallest café’s share falls even though the sample includes more of its own reviews.

| Limit per café | Café A (24) | Café B (96) | Café C (240) | Total | A’s share |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 12 | 12 | 12 | 36 | 33.3% |
| 48 | 24 | 48 | 48 | 120 | 20.0% |
| 240 | 24 | 96 | 240 | 360 | 6.7% |

The calculation counts examples. It tells us nothing about which words a model will attend to or how accurately it will describe them.

## Can an accurate quote support the wrong claim?

> I love the coffee. I waited twenty minutes to order.

A positive rating can hide a complaint. The example checks that an excerpt appears in a review from the right source and café. It flags a second quote from that same record so it won’t count twice.

An exact match for “I love the coffee” still gives us no reason to claim that service was fast. To evaluate that claim I’d show two reviewers the complete text, hide the rating and compare their judgments. The automated tests cover source matching and sample sizes. The human review is a proposed follow-up.
