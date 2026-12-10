# Inference tests

## Round-trip test (`check.py`)

Compares predictions made through `prepare()` with the pipeline called directly.
Biggest difference: **0.0** (19,276 of 20,000 test rows kept).

## Swap test (`check_swap.py`)

Shows how accuracy changes when a user answers “I don’t know”. Inputs are hidden on held-out test rows and filled by `prepare()`. Every scenario uses the same 19,301 homes.

| Hidden inputs | R² | MAE | Exact band | ±1 band | ±2 bands | ±3 bands | 
|---|---|---|---|---|---|---|
| None | 0.883 | 27.6 | 44.5% | 83.1% | 95.4% | 98.7% |
| Fans and vents | 0.881 | 28.0 | 43.6% | 82.8% | 95.3% | 98.6% | 
| Roof U-value | 0.847 | 30.9 | 41.7% | 79.8% | 93.7% | 98.1% | 
| Window U-value | 0.858 | 30.9 | 41.7% | 78.7% | 92.5% | 97.1% | 
| Wall U-value and group | 0.795 | 37.6 | 38.7% | 73.7% | 88.1% | 94.4% | 
| Wall, roof, window, fans | 0.640 | 48.1 | 34.8% | 67.9% | 82.6% | 89.6% | 
| Many inputs* | 0.444 | 65.2 | 14.6% | 50.0% | 74.0% | 85.5% | 

\*Wall, roof, window, fans, chimneys, both heating fuels, heating controls and renewables.

## Findings

- Wall information matters most among the single inputs tested.
- Hiding fans and vents makes very little difference.
- With many inputs unknown, only half of predictions are within one band.

## Planned ranges in the app

| Confidence | Range shown | Measured coverage |
|---|---|---|
| Good | ±1 band | 83.1% (all inputs known) |
| Medium | ±2 bands | 82.6% (wall, roof, window, fans unknown) |
| Low | ±3 bands | 85.5% (many inputs unknown) |

## Limitations

- 699 of 20,000 sampled rows (about 3.5%) were rejected by `prepare()` and left out.
- A few predictions are very far off.
- Hidden inputs are simulated. Wrong answers from real users are not tested.