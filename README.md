# kldiv

Kullback-Leibler divergence, `KL(p || q)`, in nats (natural log).

```python
import kldiv

kldiv.kl([0.5, 0.5], [0.5, 0.5])  # 0.0
kldiv.kl([0.9, 0.1], [0.5, 0.5])  # 0.3680642071684971
```

`python kldiv.py` prints:

```
0.0
0.3680642071684971
```

## What it does

`sum(p_i * log(p_i / q_i))` over the bins where `p_i > 0`. A zero in `p` contributes nothing. A zero in `q` is rejected, because the ratio is undefined.

Both vectors must be the same length, non-empty, and sum to 1 within `1e-8`. `p` may contain zeros. `q` must be strictly positive. Anything else raises `ValueError`.

The test recomputes `0.9 * log(0.9/0.5) + 0.1 * log(0.1/0.5)` and compares.

## Run the tests

```
python -m unittest test_kldiv.py
```

## Limits

Nats, not bits. No Jensen-Shannon and no log-probability input. Both are unchecked in `ROADMAP.md`. Standard library only.

MIT.
## Arguments

```
python kldiv.py 0.5,0.5 0.5,0.5
```

```
0.0
```

The first argument is `p`, the second is `q`. No arguments still prints both examples above.

`js_distance` is the square root of the Jensen-Shannon divergence in nats. Identical distributions score `0.0`.
