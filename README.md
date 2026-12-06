# Sum up 5 December's world news in one image

`main.py` draws a 1024×1024 newspaper-style front page summarising
Saturday 5 December 2026 — six stories (Gulf, Ukraine, Space,
Health, Washington, Markets) with a headline, a one-line summary and
a key figure each. It uses only the Python standard library + Pillow.

## Run

```sh
python3 main.py        # writes /output/entry.png
```

## Guarantees (per the bounty brief)

- Output is a PNG, 1024×1024, ~135 KB (limit: 1 MiB).
- No network access; the program only reads its own source.
- Deterministic: no clock, no randomness. Two runs produce
  byte-identical PNGs (verified: same MD5 on repeated runs).
- Stories were checked against Dec 5 2026 reporting (Reuters, AP,
  BBC, Dawn, Augerton Digest): the F-16 crash near the Strait of
  Hormuz, Russian strikes on Kyiv and a Dnipro dam, Tianwen-2's
  asteroid sample, lenacapavir reaching Zambia at ~$40/year, Mike
  Waltz named White House press secretary, and Nvidia's delayed 10-Q
  with the Nasdaq down 2.4%.
