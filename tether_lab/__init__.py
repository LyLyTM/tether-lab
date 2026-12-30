"""Exact audit helpers for the TETHER abstract (arXiv:2612.44278).

Only numbers printed in the abstract are used: 3 benchmarks, 2 backbones,
7 baselines, +32.99 pp BrowseComp-Plus accuracy and +20.35 points
MuSiQue-Ans support F1 on DeepSeek-V4.1-Flash, zero stale-pointer leakage.
No absolute scores, sample sizes, third benchmark name, second backbone
name, or ablation magnitudes are given in the abstract.
"""
from fractions import Fraction
import math

BENCHMARKS = 3
BACKBONES = 2
BASELINES = 7
METRICS = 2  # accuracy and evidence grounding
BROWSE_GAIN = Fraction(3299, 100)   # percentage points
MUSIQUE_GAIN = Fraction(2035, 100)  # F1 points (0-100 scale assumed)


def settings() -> int:
    """Benchmark x backbone settings."""
    return BENCHMARKS * BACKBONES


def claimed_comparisons() -> int:
    """Settings x baselines x metrics, if 'outperforms seven baselines in
    both accuracy and evidence grounding' holds in every setting."""
    return settings() * BASELINES * METRICS


def sign_test_p_toy(wins: int) -> Fraction:
    """One-sided sign-test p if all comparisons were independent coin flips.
    They are not (shared questions/backbones), so this is a scale toy only."""
    return Fraction(1, 2 ** wins)


def reported_gain_share() -> Fraction:
    """Gain magnitudes are printed for 1 backbone x 2 benchmarks out of
    2 backbones x 3 benchmarks settings."""
    return Fraction(2, settings())


def baseline_ceiling(gain: Fraction) -> Fraction:
    """A gain of `gain` points on a 0-100 scale caps the baseline score."""
    return Fraction(100) - gain


def min_relative_gain(gain: Fraction) -> Fraction:
    """Smallest possible relative gain, attained at the baseline ceiling."""
    return gain / baseline_ceiling(gain)


def error_cut(gain: Fraction, baseline: Fraction) -> Fraction:
    """Fraction of baseline error removed, given a baseline score."""
    if not (0 <= baseline <= baseline_ceiling(gain)):
        raise ValueError("baseline incompatible with reported gain")
    return gain / (Fraction(100) - baseline)


def gain_ratio() -> Fraction:
    return BROWSE_GAIN / MUSIQUE_GAIN


def rounding_interval(value: Fraction) -> tuple[Fraction, Fraction]:
    """True-value interval [lo, hi) for a value printed to 2 decimals."""
    half = Fraction(1, 200)
    return value - half, value + half


def zero_event_upper_bound(n: int, confidence: float = 0.95) -> float:
    """Clopper-Pearson one-sided upper bound after 0 events in n trials.
    The abstract reports zero stale-pointer leakage without n, so the
    bound cannot be pinned down from the abstract alone."""
    if n <= 0:
        raise ValueError("n must be positive")
    return 1.0 - (1.0 - confidence) ** (1.0 / n)


def n_for_zero_bound(target: float, confidence: float = 0.95) -> int:
    """Smallest n whose zero-event upper bound is at most `target`."""
    return math.ceil(math.log(1.0 - confidence) / math.log(1.0 - target))


def pointer_break_even(span_tokens: int, pointer_tokens: int,
                       summary_tokens: int) -> Fraction:
    """Toy cost model: keeping a summary costs `summary_tokens` always;
    tethering costs `pointer_tokens` plus re-reading the span with
    probability p. Returns p where expected costs tie. Exactness of the
    recovered span is not priced in."""
    if span_tokens <= 0:
        raise ValueError("span must be positive")
    return Fraction(summary_tokens - pointer_tokens, span_tokens)
