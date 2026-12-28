# OSF form answers: Right without listening

Dec 23, 2026 · @Ta

Each heading below is a field in the OSF template **Secondary Data Preregistration**. Copy the text under it into that field. Leave any field that is not listed here empty.

**Check three things yourself before you submit:** the access date, prior publications, and prior knowledge. They are statements about you.

# Metadata

## Title

Right without listening: how much of heart sound AI performance comes from recording position and patient details?

## Description

Public heart sound datasets are used to train models that detect valve disease. Some labels in these datasets can be predicted from recording position or patient details, without the sound. We compare three models on three public datasets (details only, sound only, both) and measure how much the sound adds. The main analysis is a case study of mitral and tricuspid leaks graded by echocardiography.

## Contributors

Your own name.

## License

CC-By Attribution 4.0 International. This covers the text of the registration, not the datasets.

## Subject

Medicine and Health Sciences; Engineering (biomedical engineering). Pick the closest entries in the list.

## Tags

heart sounds, phonocardiogram, valve regurgitation, shortcut learning, confounding, machine learning

# Study information

## Research questions

1. At the mitral and tricuspid positions, how much does the sound add to age and sex when detecting a leak of that valve?
2. In two other public datasets (BMD-HS and CirCor), how much does the sound add to the recorded patient details?

## Hypotheses

**Main hypothesis (directional):** at the mitral and tricuspid positions, a model given both sound and patient details has a higher AUROC than a model given age and sex only, for detecting a grade 1 or higher leak of that valve on echocardiography.

**Secondary hypotheses:**

1. Sound alone separates leak from no leak better than chance in the same case study.
2. Sound adds to patient details in BMD-HS for healthy or diseased.
3. Sound adds to patient details in BMD-HS for mitral leak or other valve disease.
4. Sound adds to patient details in CirCor for normal or abnormal outcome.

All tests and intervals are two-sided, except the shuffling test for secondary hypothesis 1, which is one-sided.

# Data description

## Datasets used

1. **A Dataset of Heart Sound Regurgitation of Patients.** 400 recordings from 100 patients at four chest positions, with an echo finding and grade. Case-study subset: 171 mitral and tricuspid recordings from 86 patients, 62 of them with a leak.
2. **BMD-HS.** 872 recordings from 109 patients. We use 854 recordings from 108 patients: 21 healthy and 87 with valve disease.
3. **CirCor DigiScope, version 1.0.3 (public part).** 3,163 recordings from 942 visits by 872 patients aged 21 or younger.

All three are observational. CirCor includes some patients who were seen twice.

## Data availability

Choose the option saying that the data are publicly available.

## Data access

All three datasets can be downloaded without an application. BMD-HS has a CC BY-NC-ND 4.0 licence, so we will not share its audio or any file made from it.

## Data identifiers

- Regurgitation dataset: https://doi.org/10.17632/jfbdvjw6sf.1, described in https://doi.org/10.1016/j.dib.2025.112081
- BMD-HS: https://github.com/sani002/HS-Dataset, described in https://arxiv.org/abs/2409.00724
- CirCor: https://doi.org/10.13026/tshs-mw03

## Access date

23 December 2026. **Change this if you downloaded or attached any dataset on another day.**

## Data collection procedures

**Regurgitation dataset:** recorded at one hospital in Jordan (King Abdullah University Hospital) with a 3M Littmann 3200 electronic stethoscope. Patients were enrolled after a cardiologist confirmed the diagnosis. The paper does not say who made the stethoscope findings or how the echo grades were assigned.

**BMD-HS:** patients came from the cardiac surgery ward of a national heart hospital in Dhaka, Bangladesh. Healthy volunteers were recorded in a university laboratory. Diagnoses were checked by echocardiography. The device was a 3M Littmann 3200. Healthy and diseased people therefore differ in age, setting and room.

**CirCor:** recorded in two screening campaigns in Northeast Brazil in 2014 and 2015. The outcome label is a paediatric cardiologist’s overall judgement from history, examination, ordinary stethoscope listening and echocardiography. The cardiologists did not see the digital recordings.

None of the three represents the general population.

## Codebook

Each dataset paper listed above describes its variables. The regurgitation dataset also has an annotation spreadsheet, and CirCor has documentation on PhysioNet.

# Variables

## Measured variables

**Outcomes**

- *Leak (case study):* 1 = echo grade 1 or higher at the valve for that position (mitral or tricuspid). 0 = trace (grade 0) or none listed.
- *BMD-HS health:* 1 = any valve disease, 0 = healthy.
- *BMD-HS mitral leak:* 1 = mitral regurgitation, 0 = other valve disease only. Healthy people are left out.
- *CirCor outcome:* 1 = abnormal, 0 = normal.

**Patient details**

- Case study: age in years, and sex.
- BMD-HS: age band, sex, residence and smoking, as yes/no columns.
- CirCor: age group, sex and pregnancy status, as yes/no columns.

**Sound measurements (14 per recording).** Each recording is filtered to 25–800 Hz and scaled to unit variance.

- Share of energy in five bands (25–50, 50–100, 100–200, 200–400, 400–800 Hz), as logs.
- Fill between beats in the same five bands: the 20th percentile of the envelope divided by the 95th, as a log.
- Spectral centroid, spread, flatness and 85% roll-off.

BMD-HS and CirCor measurements are averaged for each patient or visit. The BMD-HS mitral question uses mitral recordings only. Heartbeat segmentation is not used. Stethoscope findings are used only to identify metallic valves. File names are never given to a model.

## Missing data

- Case study: no missing age, sex or sound measurement after exclusions.
- An empty echo entry for a valve is read as no leak.
- CirCor: 74 of 942 visits have no age group. They stay in, with “not recorded” as its own group.
- BMD-HS: one patient (22) has no label and is excluded.

## Unit of analysis

- Case study: one recording per position per patient. One model is made for each position.
- BMD-HS: one patient. CirCor: one visit.

**Case-study exclusions:** from 200 mitral and tricuspid recordings, we remove 6 from three patients with metallic valves, 22 that are identical copies of another recording, and 1 silent file (E\_H\_1\_M). This leaves 171 recordings from 86 patients: 85 mitral and 86 tricuspid.

**BMD-HS exclusions:** patient 22, and 10 files in 5 identical pairs, because their position is unclear.

**CirCor exclusions:** none.

## Statistical outliers

No outliers are removed. The exclusions above were fixed without looking at how the sound measurements relate to the labels.

## Sampling weights

None are available and none are used.

# Knowledge of data

## Prior Publication/Dissemination

None. **Change this if you have published or presented anything using these datasets.**

## Prior knowledge

The labels were studied in detail before this registration, and they shaped the plan.

- All labels, echo grades, ages, positions and stethoscope findings had been seen.
- Position alone predicts the published regurgitation labels with 81.5% accuracy. Age, residence and smoking predict healthy or diseased in BMD-HS with 94.4% accuracy. Age group predicts the CirCor outcome with 55.5% accuracy.
- Age alone separates leak from no leak in the case study with an AUROC of about 0.67.
- Recording length, loudness and clipping were included in an early automatic summary of the regurgitation dataset. That summary included their correlations with the published folder label and with echo grade, and all of these were weak. Loudness is not one of the 14 measurements, because every recording is scaled to unit variance.
- The 14 sound measurements were computed on every file to check that the code runs. They were **not** compared with any real label, and no sound model was trained on real labels.
- The analysis code was written with help from an AI assistant (Claude). It was tested on shuffled labels and made-up data only. Two scoring problems found in those tests were fixed before this registration.

# Analyses

## Statistical models

All models are ridge logistic regression, so the comparison is about information and not about algorithms. Each question gets three models: details only, sound only, and both.

**Validation**

- 5 outer folds and 4 inner folds, repeated 20 times.
- Folds are split by patient. Patients who share a recording, and repeat visits, stay together.
- Scaling and the ridge strength for the sound measurements (C = 0.001, 0.01, 0.1, 1, 10 or 100) are set inside the training folds only, by log loss.
- Patient details always have a fixed ridge of C = 1.
- The AUROC compares only patients who were hidden in the same fold, added up over all folds and repeats.

**Main result:** the AUROC of “both” minus the AUROC of “details only” in the case study. The AUROCs for the mitral and tricuspid positions are averaged. The 95% interval comes from resampling patients 2,000 times, with the cross-validated predictions held fixed.

**Secondary results**

1. Sound-only AUROC in the case study, tested by shuffling labels between patients 1,000 times. The first 5 repeats are used for both the real and the shuffled labels.
2. The gain from sound in BMD-HS (two questions) and CirCor, measured in the same way as the main result.

## Effect size

A gain of 0.05 in AUROC is the smallest gain we treat as important. We make no prediction of the size.

## Statistical power

The sample is fixed by the public data. We tested the method on made-up data for one position with 86 patients, using 80 datasets per setting:

- When the sound was useless, a gain was reported in 0% of datasets, and a loss in 6%.
- When the sound alone had an AUROC of 0.64, a gain was reported in 16%.
- When the sound alone had an AUROC of 0.74, a gain was reported in 65%.

An inconclusive main result is therefore likely unless the sound is strongly informative.

## Inference criteria

The main result is worded by its 95% interval:

- Entirely above 0: “Sound adds information beyond age and sex.”
- Includes 0, with the upper end above 0.05: “Inconclusive.”
- Includes 0, with the upper end at or below 0.05: “A gain larger than 0.05 is unlikely.”
- Entirely below 0: “Adding sound made predictions worse.”

The four secondary p-values are corrected together with the Holm method at 0.05. For the three gains, the p-value is two-sided and comes from the 2,000 patient resamples. For sound alone, it is the share of shuffled scores at or above the real one.

## Assumption Violation/Model Non-Convergence

The ridge penalty keeps the model solvable when groups separate perfectly. If any fit fails, we will fix the cause, rerun every model with the same settings, and report the change.

## Reliability and Robustness Testing

The main comparison is repeated:

1. with trace leaks removed;
2. with trace counted as a leak;
3. without patients who have a sclerotic aortic valve;
4. with a leak of the other valve added to the patient details.

## Exploratory analysis

These are described with intervals and no claims:

- Sound-only AUROC in BMD-HS for ages 20–29 (21 healthy, 16 diseased), against 200 random draws of 16 diseased patients of any age with the same 21 healthy people. Both use 5 repeats.
- A second sound model using a frozen YAMNet embedding.
- Results by echo grade, for aortic leaks, and for murmur in CirCor.
- The four published labels (N, MR, TR, AR), as balanced accuracy beside the position-only score.

Any change after registration will be listed in the paper with its reason.
