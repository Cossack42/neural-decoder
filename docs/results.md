# Results tracker

Every headline number, with the commit that produced it. The README table is copied from here.

| Date | Stage | Metric | Value | Commit or file |
|---|---|---|---|---|
| 2026-10-05 | Data | Session `indy_20160407_02`: duration | 818 s at 250 Hz | `python/load_sabes.py` |
| 2026-10-05 | Data | Channels kept (firing above 0.5 Hz) | 141 of 192 | `python/load_sabes.py` |
| 2026-10-05 | Data | Bins | 16,355 at 50 ms | `python/load_sabes.py` |
| 2026-10-05 | Data | Mean firing rate | 18.9 Hz per channel | `python/load_sabes.py` |
| 2026-12-02 | Ridge | Test R², 10-bin causal window, λ = 5000 | 0.554 (vx), 0.623 (vy) | `python/ridge.py` |

## Rules

- A number goes here only if a script in this repo reproduces it.
- Replace the file name with the commit hash once the commit exists.
- When a number is superseded, keep the old row and add a new one.
