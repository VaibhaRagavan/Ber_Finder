# Model log

Unless noted in the row, XGBoost runs use the same train/test split (seed 45), the same cleaning (BER from -50 to 1500), clip 1500 and the same XGBoost settings. Metrics are on the held-out test set. Exact band and within 1 band use the earlier 15-band scale.

**Names used below**
- `XGBR`: XGBoost baseline with 11 columns
- `XGBR_base1`: the original 11 columns plus first floor area
- `XGBR_base2`: the original 11 columns with window U-value binned to 6 values and roof U-value binned to 4 buckets
- `XGBR_base3`: the final feature set
- `XGBR_final_model`: base3 with cleaning and grouped fuels inside the pipeline

| # | File | What changed | R² | MAE | MedAE | Exact band | Within 1 band | Best iter | Size MB |
|---|---|---|---|---|---|---|---|---|---|
| 0 | `Random forest`, run 1 | First model: original 9 columns, 25 trees, leaf 6, max_samples 0.2 (uncleaned test set) | 0.5941 | 51.91 | 28.96 | 0.3331 | 0.6450 | n/a | 25.8 |
| 1 | `XGBoost`, old features | depth 10, lr 0.05, no clip (uncleaned test set) | 0.6277 | 51.60 | 29.26 | 0.3262 | 0.6430 | n/a | 17.1 |
| 2 | `XGBR` | 11 columns (starting XGBoost baseline) | 0.7603 | 44.16 | 25.84 | 0.3508 | 0.6875 | 610 | 16.1 |
| 3 | `XGBR_ff1` | + ground, first and second floor area | 0.7623 | 43.91 | 25.61 | 0.3530 | 0.6901 | 801 | 20.1 |
| 4 | `XGBR_ff2` | ff1 + footprint ratio | 0.7628 | 43.88 | 25.58 | 0.3528 | 0.6900 | 798 | 19.7 |
| 5 | `XGBR_base1` | baseline + first floor area only | 0.7619 | 43.94 | 25.63 | 0.3526 | 0.6898 | 888 | 21.4 |
| 6 | `XGBR_uv1` | base1 + exact window U-value | 0.8114 | 38.96 | 22.86 | 0.3796 | 0.7319 | 712 | 18.6 |
| 7 | `XGBR_uv1_1` | base1 + window in 6 values | 0.8068 | 39.43 | 23.01 | 0.3771 | 0.7285 | 689 | 17.8 |
| 8 | `XGBR_ur1` | uv1_1 + roof binned (exact value) | 0.8562 | 34.89 | 21.24 | 0.3982 | 0.7618 | 771 | 20.0 |
| 9 | `XGBR_ur1_1` | uv1_1 + roof from the year only | 0.8068 | 39.39 | 22.98 | 0.3780 | 0.7287 | 768 | 19.7 |
| 10 | `XGBR_ur_a` | roof in attic buckets | 0.8358 | 37.32 | 22.59 | 0.3847 | 0.7383 | 782 | 19.0 |
| 11 | `XGBR_ur_b` | roof in joist buckets | 0.8480 | 35.90 | 21.87 | 0.3920 | 0.7526 | 736 | 18.0 |
| 12 | `XGBR_ur_aby` | roof A + B + year columns | 0.8480 | 35.89 | 21.82 | 0.3921 | 0.7521 | 677 | 17.4 |
| 13 | `XGBR_ur_abym` | roof as the mean of A, B and year | 0.8479 | 35.90 | 21.80 | 0.3914 | 0.7521 | 756 | 17.8 |
| 14 | `XGBR_ud` | ur_b + door U-value | 0.8513 | 35.41 | 21.41 | 0.3969 | 0.7578 | 972 | 23.7 |
| 15 | `XGBR_uf` | ud + floor U-value | 0.8579 | 34.60 | 20.98 | 0.4015 | 0.7648 | 848 | 20.6 |
| 16 | `XGBR_base2` | without first floor, door and floor U-values | 0.8469 | 35.99 | 21.85 | 0.3912 | 0.7520 | 775 | 18.9 |
| 17 | `XGBR_uw1` | base2 + raw wall U-value | 0.8765 | 32.31 | 19.97 | 0.4150 | 0.7869 | 709 | 18.6 |
| 18 | `XGBR_uw1_1` | base2 + wall U-value | 0.8671 | 33.63 | 20.79 | 0.4035 | 0.7734 | 733 | 18.1 |
| 19 | `XGBR_drv` | wall binned, ventilation dropped, fans kept | 0.8694 | 33.34 | 20.63 | 0.4048 | 0.7762 | 710 | 18.16 |
| 20 | `XGBR_fwd` | drv + raw wall description (14 labels, 1,533 blanks) | 0.8731 | 32.85 | 20.25 | 0.4101 | 0.7811 | 762 | 20.2 |
| 21 | `XGBR_fwd1` | wall grouped into 9 groups | 0.8731 | 32.84 | 20.24 | 0.4101 | 0.7810 | 762 | 20.17 |
| 22 | `XGBR_shw` | fwd1 + solar hot water | 0.8736 | 32.72 | 20.13 | 0.4113 | 0.7830 | 894 | 22.7 |
| 23 | `XGBR_SHR` | shw + space heating renewables | 0.8862 | 31.06 | 19.20 | 0.4236 | 0.8004 | 769 | 19.8 |
| 24 | `XGBR_HSC` | SHR + heat control category | 0.9010 | 28.09 | 16.65 | 0.4589 | 0.8407 | 945 | 23.43 |
| 25 | `XGBR_base3` | dropped solar hot water | 0.8990 | 28.65 | 17.32 | 0.4489 | 0.8327 | 728 | 19.21 |
| 26 | `XGBR_final_model` | cleaning and grouped fuels moved into the pipeline | 0.8993 | 28.60 | 17.23 | 0.4503 | 0.8335 | 797 | 23.9 |
| 27 | `XGBR_final_model` | New band limits applied | 0.8994 | 28.60 | 17.23 | 0.4503 | 0.8335 | 797 | 23.9 |

## Notes

- **Solar hot water:** `XGBR_HSC` scores slightly better (MAE 28.09) than the final model (28.60). It was left out because the feature importance is very low , so it may be noisy.
- **Final retrain:** after correcting a fuel label spelling, the final model scored R² 0.8994 and MAE 28.60.
- **A0–G band scale:** on this scale the final model scores 65.5% exact band and 95.8% within 1 band. Only the scale changed, so don't compare these with the table.
