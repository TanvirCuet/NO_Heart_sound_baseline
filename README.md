# Right without listening: code and results

Code for the paper "Right without listening: how much of heart sound classification performance comes from recording position and patient details?"

## Data (download these yourself)

- Regurgitation dataset: https://doi.org/10.17632/jfbdvjw6sf.1
- BMD-HS: https://github.com/sani002/HS-Dataset (licence CC BY-NC-ND 4.0)
- CirCor DigiScope 1.0.3: https://doi.org/10.13026/tshs-mw03

No audio is included here. The scripts also create `features_bmd.csv` and `yamnet_features.npz`, which contain measurements made from BMD-HS. **Do not share those two files**, because the BMD-HS licence does not allow derived files.

## Run order

The notebooks look for the data under `/kaggle/input` and write to `/kaggle/working`, as on Kaggle.

1. `01_no_sound_audit.ipynb`: duplicate files, and predicting labels without sound
2. `02_main_analysis.ipynb`: the 14 sound measurements, the main and secondary tests, and the repeated analyses
3. `03_pretrained_network_and_other_checks.ipynb`: YAMNet, murmur check, echo grade and published labels (needs internet)
4. `04_added_checks.py`: sample-size check and chance check. Run it from this folder, after step 3.
5. `python 05_classical_models.py real`: SVM, k-nearest neighbours, naive Bayes, random forest and gradient boosting. Run it from this folder, after step 3 (about 4 minutes on 4 cores). `fake` instead of `real` tests it on simulated data. It writes one table per model; `results/classical_models.csv` joins them.
6. `figures/draw_figure1.py <features_regurgitation.csv> <features_bmd.csv> <output.png>` and `figures/draw_figure2.py`

`results/` holds the result tables behind the paper, with every recording kept. In these files, "leak" means regurgitation.

## Duplicate recordings

The regurgitation dataset has 17 pairs of byte-identical (duplicate) recordings, listed in `results/copied_recordings.csv`. They are kept in the main analysis. The saved plan removed them, and all analyses were first run that way. After those results were known, the author decided to keep every recording, and the analyses were run again. `KEEP_COPIES` in cell 1 of notebooks 2 and 3 switches between the two. `results/duplicates_removed/` holds the results without the duplicates. CirCor has no duplicates, so its unchanged rows in the notebook 3 and step 5 tables were reused from the first run. The sample-size check now draws 97 patients (39 with a murmur) instead of 86 (31). Notebooks 2 and 3 are saved without their printed output.

## When the plan was saved

`frozen_plan/` holds the analysis plan and code as saved before the first run on real labels, with dates and SHA-256 fingerprints in `FROZEN.txt`. The plan was **not** publicly registered. The plan file was written as a registration form that was never submitted. The checks in step 4 were added after the planned and exploratory results were known. The models in step 5 were added last. Their settings were saved before they were run, although a random forest had already been tried once on the case study (`results/duplicates_removed/review_random_forest.csv`).

## Versions

See `requirements.txt` (Python 3.13).
