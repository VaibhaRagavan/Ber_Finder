# BER Finder

Estimates a home's Building Energy Rating (BER) from details a homeowner can provide. It predicts the energy value in kWh/m²/yr and shows the matching A0–G band.

> This is an estimate from a machine learning model, not an official BER assessment.

**Live demo:** https://huggingface.co/spaces/Va24/Ber_calculator.

**Model card:** https://huggingface.co/Va24/ber-finder-xgboost

## Data

- Source: SEAI BER public search dataset (about 1.47M records, 252 columns) https://ndber.seai.ie/BERResearchTool/ber/search.aspx
- Split: 70% train, 30% test (`random_state=45`)
- Features: limited to what a homeowner could realistically answer, such as county, year built, floor area, dwelling type, fuels, wall, roof and window details, heating controls and renewables

## Data cleaning

- Loaded the tab-separated file with `latin-1` encoding and quoting turned off, which fixed a load error
- Removed rows with a future build year
- Removed impossible BER values (below -50 or above 1500; the largest was 32,134)
- Handled ventilation-related columns that were blank together, mostly in new A-rated homes
- Grouped wall types, window U-values, roof U-values and fuels into simpler categories

## Model training

- Started with a Random Forest baseline, then moved to XGBoost
- Used a validation split with early stopping (depth 10, learning rate 0.05)
- Random search (15 draws) gave only a very small gain
- 5-fold cross-validation: R² 0.898 ± 0.001
- Left out heating system efficiency. It improved accuracy, but users are unlikely to know it, and estimating it added almost nothing

## Progress

![R² at each stage](results/progress.png)

| Stage | R² |
|---|---|
| Random Forest baseline | 0.594 |
| XGBoost, same features | 0.628 |
| Cleaned data, 11 columns* | 0.760 |
| + floor area and window U-value | 0.807 |
| + roof U-value | 0.856 |
| + wall U-value | 0.867 |
| + heating controls and renewables | 0.901 |
| Final model | 0.899 |

\*Cleaning also changed the test set, so this step is not a like-for-like gain.

The final model leaves out solar hot water, which the 0.901 run included.

Early runs in the log were scored on the old 15-band scale, so their band columns are not comparable with the Results table. R² and MAE can still be compared.

[Full model log](results/model_logs.md)

## Results

Bands use the new A0 to G scale.

| Metric | Test score |
|---|---|
| R² | 0.899 |
| MAE | 28.6 kWh/m²/yr |
| Exact band | 65.5% |
| Within one band | 95.8% |

## Band scales

| Scale | Bands | Upper limits (kWh/m²/yr) | Used for |
|---|---|---|---|
| Old (15 bands) | A1 to G | 25, 50, 75, 100, 125, 150, 175, 200, 225, 260, 300, 340, 380, 450 | early experiment log |
| New (8 bands) | A0 to G | 42, 75, 150, 225, 275, 325, 375 | headline results, missing-input tests, the app |

## Missing inputs

Users can answer "I don't know". I tested this by hiding known values on a 20,000-row sample of the test set, run through the app's input checks, using the new A0–G bands.

| Inputs | Within 1 band | Within 2 bands |
|---|---|---|
| All known | 95.4% | 99.3% |
| Many hidden | 74.0% | 87.1% |

## Limitations

- Accuracy drops noticeably when wall, roof and window details are unknown
- Predictions are only as reliable as the recorded data
- Floor area and build year outside the supported range are rejected

## Run locally

```
pip install -r requirements.txt
python app.py
```

## Project structure

```
dataset/           sample data only (the full dataset is not in the repo)
models/            saved final model
notebooks/         data checks and training
results/           result tables and graphs
src/               config, data loading, preprocessing, evaluation, inference
check.py           checks inference matches the pipeline
check_swap.py      checks accuracy when inputs are hidden ("I don't know")
app.py             Gradio app
names_values.py    option values for the app
requirements.txt   pinned requirements
```
