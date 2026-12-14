# Inference tests

## Round-trip test (`check.py`)

Compares predictions made through `prepare()` with the pipeline called directly.
Biggest difference: **0.0** (19,276 of 20,000 test rows kept).

## Swap test (`check_swap.py`)

Shows how accuracy changes when a user answers “I don’t know”. Inputs are hidden on held-out test rows and filled by `prepare()`. Every scenario uses the same 19,301 homes.

| Hidden inputs | R² | MAE | Exact band | ±1 band | ±2 bands | ±3 bands |
|---|---|---|---|---|---|---|
| None | 0.893 | 29.1 | 65.1% | 95.6% | 99.4% | 99.9% |
| Fans and vents | 0.890 | 29.5 | 64.4% | 95.4% | 99.4% | 99.9% |
| Roof U-value | 0.857 | 32.7 | 62.1% | 94.2% | 99.1% | 99.9% |
| Window U-value | 0.873 | 32.4 | 61.3% | 94.1% | 99.2% | 99.9% |
| Wall U-value and group | 0.817 | 39.4 | 57.3% | 89.2% | 97.3% | 99.5% |
| Wall, roof, window, fans | 0.683 | 50.4 | 52.7% | 83.8% | 94.0% | 97.9% |
| Many inputs* | 0.430 | 70.2 | 32.6% | 74.1% | 90.4% | 96.9% |

\*Wall, roof, window, fans, chimneys, both heating fuels, heating controls and renewables.

## Findings

- Wall information matters most among the single inputs tested.
- Hiding fans and vents makes very little difference.
- With many inputs unknown, only half of predictions are within one band.

## Planned ranges in the app


| Confidence | Range shown | Used when | Measured coverage |
|---|---|---|---|
| Good | ±1 band | No inputs defaulted | 95.6% (all inputs known) |
| Medium | ±1 band | 1 to 7 inputs defaulted | 83.8% (wall U-value and group, roof, window, fans hidden) |
| Low | ±2 bands | 8 or more inputs defaulted | 90.4% (many inputs hidden) |

## Limitations

- 699 of 20,000 sampled rows (about 3.5%) were rejected by `prepare()` and left out.
- A few predictions are very far off.
- Hidden inputs are simulated. Wrong answers from real users are not tested.