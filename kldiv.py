"""kldiv

Two distributions can look close and still disagree where it matters. kldiv is KL(p || q) in nats.

Standard library only. No network calls.
"""
import math

import sys

def kl(p, q):
    if len(p) != len(q) or not p:
        raise ValueError("shape")
    if abs(sum(p) - 1) > 1e-8 or abs(sum(q) - 1) > 1e-8:
        raise ValueError("must sum to 1")
    if any(x < 0 for x in p) or any(x <= 0 for x in q):
        raise ValueError("q must be positive and p non-negative")
    return sum(pi * math.log(pi / qi) for pi, qi in zip(p, q) if pi > 0)


def js_distance(p, q):
    if len(p) != len(q) or not p:
        raise ValueError("shape")
    mid = [(a + b) / 2 for a, b in zip(p, q)]
    div = 0.5 * kl(p, mid) + 0.5 * kl(q, mid)
    return math.sqrt(div)


def main():
    if len(sys.argv) > 1:
        try:
            p = [float(x) for x in sys.argv[1].split(",")]
            q = [float(x) for x in sys.argv[2].split(",")]
            print(kl(p, q))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python kldiv.py P Q\n")
            raise SystemExit(2)
        return

    print(kl([0.5, 0.5], [0.5, 0.5]))
    print(kl([0.9, 0.1], [0.5, 0.5]))



if __name__ == "__main__":
    main()
