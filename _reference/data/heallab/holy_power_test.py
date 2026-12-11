"""The healer lab's Holy Power test (2026-12-11, upstream's EV-0290): a paladin's critical heal is 150% of a normal one without the talent,
175% at 5/5, and HOLY_POWER_WHOLE_CRIT = True gives the 225% the lab had from 2026-10-31 to 2026-12-11.

    python _reference/data/heallab/holy_power_test.py
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import paladin as P   # noqa: E402
import tables as T    # noqa: E402

WANT = [(0, False, 1.50), (1, False, 1.55), (5, False, 1.75), (5, True, 2.25)]


def main():
    bad = 0
    keep = T.HOLY_POWER_WHOLE_CRIT
    for rank, whole, want in WANT:
        T.HOLY_POWER_WHOLE_CRIT = whole
        got = P.Healer({"Holy Power": rank}).crit_mult(None)
        ok = abs(got - want) < 1e-9
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} Holy Power {rank}/5, whole crit {whole}: {got:.3f} (want {want:.2f})")
    T.HOLY_POWER_WHOLE_CRIT = keep
    if keep:
        bad += 1
        print("FAIL HOLY_POWER_WHOLE_CRIT is on: the lab would play 225%")
    print(f"holy_power_test: {bad} failures")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
