# Session notes

Three lines after every session, newest first: what I did, one number, what comes next.

## 2026-12-02 (Wed)

- **Did:** 2 to 3 hours on the ridge maths with ChatGPT, then wrote `python/ridge.py` with an AI coding mentor (hints, then direct fixes for several bugs when I asked) and `get_spikes_with_history` from the Kording Lab Neural_Decoding package as the model for `make_lagged`. Notes in `docs/notes/ND_S2.pdf`. Covers lagged features, Y alignment, chronological split, standardisation, closed-form ridge, λ sweep on validation, R².
- **Number:** test R² 0.554 (vx) and 0.623 (vy), λ = 5000.
- **Next:** comment `ridge.py`, write `tests/test_ridge.py`, try a log-spaced λ grid.

## 2026-11-25 (Wed) (committed late, on 2026-12-02)

- **Did:** reading and worked explanations with ChatGPT: the covariate matrix, `get_spikes_with_history` and `get_R2` from the Kording Lab Neural_Decoding package line by line, and train, validation and test splits. Notes in `docs/notes/ND_S1.pdf`.
- **Number:** no new numbers.
- **Next:** finish `make_lagged`, then the ridge baseline.

## 2026-11-19 (Thu) (committed late, on 2026-12-02)

- **Did:** with an AI coding mentor in hint-only mode, read `python/load_sabes.py` and worked out lagged features: row t uses bins t-9 to t, 1,410 features, 500 ms of history. Decided to drop the first n_lags - 1 rows and trim Y in a helper.
- **Number:** no new numbers.
- **Next:** finish `make_lagged`, then the ridge baseline.

## 2026-10-19 (Mon) (committed late, on 2026-12-02)

- **Did:** finished Glaser et al. 2020; added reading notes and the week 2 log.
- **Number:** none.
- **Next:** fill in the Glaser answers, then the ridge baseline.

## 2026-10-16 (Fri) (committed late, on 2026-12-02)

- **Did:** watched StatQuest on ridge regression.
- **Number:** none.
- **Next:** read Glaser.

## 2026-10-08 (Thu)

- **Did:** set up the repo: structure, docs, lint, two binning tests, CI on push.
- **Number:** 2 tests passing.
- **Next:** ridge regression baseline with lagged bins.

## 2026-10-05 (Mon)

- **Did:** loaded Sabes session `indy_20160407_02`, binned at 50 ms, plotted the raster.
- **Number:** 141 active channels, 18.9 Hz mean rate.
- **Next:** ridge regression baseline with lagged bins.
