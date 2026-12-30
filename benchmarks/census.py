"""Print the exact-arithmetic census of the TETHER abstract numbers."""
from fractions import Fraction

from tether_lab import (
    BROWSE_GAIN, MUSIQUE_GAIN, baseline_ceiling, claimed_comparisons,
    error_cut, gain_ratio, min_relative_gain, n_for_zero_bound,
    pointer_break_even, reported_gain_share, settings, sign_test_p_toy,
    zero_event_upper_bound,
)


def main() -> None:
    print("== Luoi thiet ke (3 benchmark x 2 backbone x 7 baseline x 2 metric) ==")
    print(f"settings={settings()} claimed_comparisons={claimed_comparisons()}")
    print(f"sign-test toy p (doc lap, chi de do thang) = 2^-84 ~ {float(sign_test_p_toy(84)):.3e}")
    print(f"ti le o co bien do gain in ra = {reported_gain_share()} "
          f"(1/2 backbone, 2/3 benchmark)")
    print()
    print("== Gain khong kem diem tuyet doi ==")
    for name, gain in (("BrowseComp-Plus accuracy", BROWSE_GAIN),
                       ("MuSiQue-Ans support F1", MUSIQUE_GAIN)):
        print(f"{name}: +{float(gain):.2f} diem -> baseline <= "
              f"{float(baseline_ceiling(gain)):.2f}, gain tuong doi >= "
              f"{float(min_relative_gain(gain)) * 100:.2f}%")
        for base in (0, 20, 40, 60):
            if Fraction(base) <= baseline_ceiling(gain):
                print(f"  baseline {base:>2}: cat loi "
                      f"{float(error_cut(gain, Fraction(base))) * 100:.2f}%")
    print(f"ti le hai gain = {gain_ratio()} ~ {float(gain_ratio()):.4f} "
          f"(khac metric/benchmark/baseline, khong so truc tiep duoc)")
    print()
    print("== Zero stale-pointer leakage, khong mau so ==")
    for n in (100, 299, 500, 1000, 2995):
        print(f"  0/{n}: can tren CP95 mot phia = "
              f"{zero_event_upper_bound(n) * 100:.4f}%")
    print(f"can n>={n_for_zero_bound(0.01)} de can <1%, "
          f"n>={n_for_zero_bound(0.001)} de can <0,1%")
    print()
    print("== Do choi chi phi token: summary vs pointer + doc lai ==")
    for span, ptr, summ in ((500, 10, 50), (500, 10, 100), (2000, 10, 100),
                            (200, 10, 50)):
        p = pointer_break_even(span, ptr, summ)
        print(f"  span={span} pointer={ptr} summary={summ}: hoa von tai "
              f"p={p} ~ {float(p) * 100:.1f}% xac suat doc lai")


if __name__ == "__main__":
    main()
