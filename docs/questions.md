# Questions and ideas

A parking spot, so side thoughts don't derail a session. Move an item to the decision log or a weekly log when it is answered.

## Open

- Does restricting to M1 channels change R²?
- How much accuracy is lost going from 50 ms to 20 ms bins?
- How many channels can the Pico process inside one bin before it misses a deadline?
- Does including the concurrent bin improve prediction? Compare previous 9 bins plus current against previous bins only, and different window lengths.
- Temporal window (how many bins) versus neural-to-movement lag (how far apart in time): these are separate choices. Which should I tune first?
- Would bins after the movement ever be useful here (offline only)?
- My notes mix up "covariate matrix" and "covariance matrix". Do I have these straight, and does covariance play any part in ridge?
- My reading says to randomise before splitting, but time series must keep their order. Why does the general rule not apply here?

## Answered

_None yet._
