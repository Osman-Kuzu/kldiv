# kldiv

Two distributions can look close and still disagree where it matters. kldiv is KL(p || q) in nats.

Field: Mathematics.

## Run

```
python kldiv.py
```

## Output from this machine

```
0.0
0.3680642071684971
```

## Test

```
python -m unittest test_kldiv.py
```

Those tests passed before this commit.

## Limits

- Standard library only.
- No model weights and no network calls.
- Later items in ROADMAP.md are not implemented.

