"""Reproduce one review selection calculation with anonymous archive sizes."""
from dataclasses import dataclass
import argparse

ARCHIVES = (1395, 4665, 37800, 210, 19861)


def sample_sizes(archives, cap):
    """How many examples can each game supply before further quality checks?"""
    if type(cap) is not int or cap < 1:
        raise ValueError("Use a positive integer cap")
    if any(type(n) is not int or n < 0 for n in archives):
        raise ValueError("Archive counts must be nonnegative integers")
    return tuple(min(n, cap) for n in archives)


@dataclass(frozen=True)
class Review:
    source: str
    game: str
    review_id: str
    stars: int
    text: str


def verified_quotes(reviews, citations):
    """Return one status per (source, game, review_id, verbatim excerpt) tuple."""
    index = {}
    for review in reviews:
        key = (review.source, review.game, review.review_id)
        if key in index and index[key] != review.text:
            raise ValueError("Conflicting source text for one review")
        index[key] = review.text
    seen = set()
    for source, game, rid, excerpt in citations:
        key = source, game, rid
        if key not in index:
            yield "missing source"
        elif not excerpt.strip() or excerpt not in index[key]:
            yield "unverified text"
        elif key in seen:
            yield "repeated source"
        else:
            seen.add(key)
            yield "matched"


def run(cap):
    counts = sample_sizes(ARCHIVES, cap)
    print(f"{sum(counts):,} of {sum(ARCHIVES):,} saved reviews ({sum(counts)/sum(ARCHIVES):.2%})")
    print("Game    Saved   Selected   Archive covered   Share of examples")
    for game, saved, selected in zip("ABCDE", ARCHIVES, counts):
        print(f"{game}     {saved:7,}   {selected:8,}   {selected/saved:15.2%}   {selected/sum(counts):17.2%}")
    reviews = [Review("demo", "D", "1", 5, "Love this game. Joining takes ten minutes.")]
    citations = [("demo", "D", "1", s) for s in
                 ("Joining takes ten minutes.", "Love this game.", "Joining is easy.")]
    for citation, status in zip(citations, verified_quotes(reviews, citations)):
        print(status, repr(citation[-1]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cap", type=int, default=40)
    args = parser.parse_args()
    if args.cap < 1:
        parser.error("cap must be positive")
    run(args.cap)
