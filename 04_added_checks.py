# Extra checks added during the pre-submission review, after all other results were known.
# 1. Would this method notice an audible finding in a sample as small as the case study?
# 2. How big a gain or loss appears by chance when sound is unrelated to the patient?
# A third check, one random forest, was replaced by the five models in 05_classical_models.py.
import json, sys, time
import matplotlib; matplotlib.use("Agg")
nb = json.load(open("03_pretrained_network_and_other_checks.ipynb"))["cells"]
display = print
for i, c in enumerate(nb):                                   # reuse the paper's own code, up to the scoring functions
    if c["cell_type"] == "code" and i <= 19:
        exec("".join(l for l in c["source"] if not l.lstrip().startswith(("%", "!"))))
sys.stdout.reconfigure(line_buffering=True)
import pandas as pd, numpy as np
from joblib import Parallel, delayed
SETS = {"14 measurements": SIMPLE, "YAMNet": YAM, "YAMNet, 4x faster": FAST}
R = 5
def score(X, y, g, n=0): return auroc(test_model(X, y, g, n, repeats=R, jobs=1), y)[0]
t0 = time.time(); out = {}

heard = outcome[outcome["Murmur"] != "Unknown"].drop_duplicates("group").reset_index(drop=True)   # one visit per patient
murmur = (heard["Murmur"] == "Present").to_numpy().astype(int)
print(len(heard), murmur.sum())
def draw(seed, cols, n=97, pos=39):
    r = np.random.default_rng(seed)
    k = np.r_[r.choice(np.flatnonzero(murmur == 1), pos, False), r.choice(np.flatnonzero(murmur == 0), n - pos, False)]
    return score(heard[cols].to_numpy()[k], murmur[k], np.arange(n))
rows = {}
for name, cols in ({} if "chance" in sys.argv else SETS).items():     # "chance" runs only check 2
    v = np.array(Parallel(-1)(delayed(draw)(s, cols) for s in range(200)))
    rows[name] = dict(mean=v.mean(), low=np.percentile(v, 2.5), high=np.percentile(v, 97.5), above_half=(v > .5).mean(), above_065=(v > .65).mean())
    print(name, rows[name], round(time.time() - t0))
if rows: pd.DataFrame(rows).T.to_csv("review_small_sample_check.csv")
if "small" in sys.argv: sys.exit()                             # "small" runs only check 1

people = np.unique(np.concatenate([t["group"] for t in case.values()]))
ids = np.unique(np.concatenate([t["pid"] for t in case.values()]))
def scores(cols, seed=None):
    s, g, d = [], [], []
    m = dict(zip(ids, ids if seed is None else np.random.default_rng(seed).permutation(ids)))
    for t in case.values():
        D = t[CASE_DETAILS].to_numpy(float); S = t[cols].to_numpy(float)
        if seed is not None:                                # give each patient the sound of another patient
            look = {p: i for i, p in enumerate(t["pid"])}; free = [i for p, i in look.items() if m.get(p) not in look]
            used = {look[m[p]] for p in look if m[p] in look}; rest = iter(sorted(set(range(len(t))) - used))
            S = S[[look[m[p]] if m[p] in look else next(rest) for p in t["pid"]]]
        s.append(score(S, t["y"], t["group"])); b = score(np.hstack([D, S]), t["y"], t["group"], 2)
        g.append(b)
        if seed is None: d.append(score(D, t["y"], t["group"], 2))
    return np.mean(s), np.mean(g), (np.mean(d) if d else None)
rows = {}
for name, cols in SETS.items():
    N = 1000 if name.startswith("14") else 200
    s, b, d = scores(cols)
    z = np.array([x[:2] for x in Parallel(-1)(delayed(scores)(cols, k) for k in range(N))])
    gain, null = b - d, z[:, 1] - d
    two = lambda real, nul: min(1, 2 * (1 + min((nul <= real).sum(), (nul >= real).sum())) / (1 + len(nul)))
    rows[name] = dict(shuffles=N, sound=s, sound_null_low=np.percentile(z[:, 0], 2.5), sound_null_mean=z[:, 0].mean(), sound_null_high=np.percentile(z[:, 0], 97.5), sound_p=two(s, z[:, 0]),
        gain=gain, gain_null_low=np.percentile(null, 2.5), gain_null_mean=null.mean(), gain_null_high=np.percentile(null, 97.5), gain_p=two(gain, null))
    print(name, rows[name], round(time.time() - t0))
    pd.DataFrame(rows).T.to_csv("review_chance_check.csv")

for s, t in case.items(): print(s, t.groupby("y")[["age", "female"]].agg(["mean", "std", "count"]).round(3).to_string())
allp = pd.concat(case.values()).groupby("pid").agg(y=("y", "max"), age=("age", "first"), f=("female", "first")); print(allp.groupby("y").agg(["mean", "std", "count", "sum"]).round(2).to_string())
print("DONE")
