# Classical machine learning models on the 14 sound measurements.
# Added after all other results were known. Settings were fixed before any of these scores was seen. Every model is reported.
# Usage: python 05_classical_models.py real|fake [model names]
import json, sys, warnings
import matplotlib; matplotlib.use("Agg")
NOTEBOOK = "03_pretrained_network_and_other_checks.ipynb"
import numpy as np, pandas as pd
from joblib import Parallel, delayed
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
warnings.filterwarnings("ignore")
MODELS = {                      # name: (how to build it, values tried inside the training folds)
    "SVM": (lambda c, s: SVC(C=c, gamma="scale"), [0.1, 1, 10]),
    "k-nearest neighbours": (lambda k, s: KNeighborsClassifier(k), [5, 11, 21]),
    "Naive Bayes": (lambda _, s: GaussianNB(), [None]),
    "Random forest": (lambda _, s: RandomForestClassifier(500, min_samples_leaf=5, random_state=s), [None]),
    "Gradient boosting": (lambda _, s: GradientBoostingClassifier(n_estimators=100, learning_rate=0.05, max_depth=2, subsample=0.8, random_state=s), [None]),
}
SEED, REPEATS, RESAMPLES = 42, 5, 2000

def score(m, X): return m.decision_function(X) if hasattr(m, "decision_function") else m.predict_proba(X)[:, 1]
def scaled(A, B):
    mean, sd = A.mean(0), A.std(0); sd[sd < 1e-12] = 1
    return (A - mean) / sd, (B - mean) / sd
def one_repeat(name, X, y, g, seed):
    build, values = MODELS[name]
    out, fold = np.empty(len(y)), np.empty(len(y), int)
    for f, (train, hidden) in enumerate(StratifiedGroupKFold(5, shuffle=True, random_state=seed).split(X, y, g)):
        best = values[0]
        if len(values) > 1:
            total = np.zeros(len(values))
            for a, b in StratifiedGroupKFold(4, shuffle=True, random_state=seed).split(X[train], y[train], g[train]):
                A, B = scaled(X[train][a], X[train][b])
                if len(set(y[train][b])) == 2:
                    total += [roc_auc_score(y[train][b], score(build(v, seed).fit(A, y[train][a]), B)) for v in values]
            best = values[int(np.argmax(total))]
        A, B = scaled(X[train], X[hidden])
        out[hidden], fold[hidden] = score(build(best, seed).fit(A, y[train]), B), f
    p, n = y == 1, y == 0
    together = fold[p][:, None] == fold[n]                          # only patients hidden at the same time are compared
    return ((out[p][:, None] > out[n]) + 0.5 * (out[p][:, None] == out[n])) * together, together
def auroc(pairs, y, w):
    wins, total = pairs
    return ((w[:, y == 1] @ wins) * w[:, y == 0]).sum(1) / ((w[:, y == 1] @ total) * w[:, y == 0]).sum(1)
def compare(name, parts):
    people = np.unique(np.concatenate([g for *_, g in parts]))
    picks = np.vstack([np.ones(len(people)), np.random.default_rng(SEED).multinomial(len(people), np.ones(len(people)) / len(people), RESAMPLES)])
    s = {}
    for m in ("details", "sound", "both"):
        v = []
        for D, S, y, g in parts:
            X = {"details": D, "sound": S, "both": np.hstack([D, S])}[m]
            r = Parallel(-1)(delayed(one_repeat)(name, X, y, g, SEED + k) for k in range(REPEATS))
            v.append(auroc((sum(a.astype(float) for a, _ in r), sum(b.astype(float) for _, b in r)), y, picks[:, np.searchsorted(people, g)].astype(float)))
        s[m] = np.mean(v, 0)
    s["gain"] = s["both"] - s["details"]
    return {k: x for m, v in s.items() for k, x in ((m, v[0]), (m + "_low", np.nanpercentile(v[1:], 2.5)), (m + "_high", np.nanpercentile(v[1:], 97.5)))}

if __name__ == "__main__":
    mode, chosen = sys.argv[1], sys.argv[2:] or list(MODELS)
    if mode == "fake":
        r = np.random.default_rng(1); y = np.r_[np.ones(31, int), np.zeros(55, int)]; g = np.arange(86); D = r.normal(size=(86, 2))
        for kind, shift in (("useless sound", 0), ("useful sound", 1.2)):
            S = r.normal(size=(86, 14)); S[:, :3] += shift * y[:, None]
            for m in chosen:
                c = compare(m, [(D, S, y, g)]); print(m, kind, {k: round(float(c[k]), 3) for k in ("details", "sound", "both")})
        sys.exit()
    import re
    ours = dict(auroc=auroc, scaled=scaled, one_repeat=one_repeat, compare=compare, score=score, REPEATS=REPEATS)
    display = print
    for i, c in enumerate(json.load(open(NOTEBOOK))["cells"]):      # the paper's own tables: same patients, same targets
        if c["cell_type"] == "code" and i <= 17: exec("".join(c["source"]))
    globals().update(ours)
    num = lambda t, D: (np.asarray(D, float), t[SIMPLE].to_numpy(float), t["y"].to_numpy(int), t["group"].to_numpy())
    heard = outcome[outcome["Murmur"] != "Unknown"].reset_index(drop=True); heard["y"] = (heard["Murmur"] == "Present").astype(int)
    B, C = ["Age", "Gender", "Smoker", "Lives"], ["Age", "Sex", "Pregnancy status"]
    Q = {"Case study: regurgitation": [num(t, t[CASE_DETAILS]) for t in case.values()], "BMD-HS: healthy or diseased": [num(health, yes_no(health, B))],
         "BMD-HS: mitral regurgitation or other disease": [num(mitral, yes_no(mitral, B))], "CirCor: abnormal outcome": [num(outcome, yes_no(outcome, C))], "CirCor: murmur": [num(heard, yes_no(heard, C))]}
    assert SEED == 42 and SIMPLE == NAMES and len(SIMPLE) == 14 and not LABELS_ARE_SHUFFLED
    for m in chosen:
        t = pd.DataFrame({q: compare(m, p) for q, p in Q.items()}).T
        t.insert(0, "model", m); t.to_csv(f"classical_{m.replace(' ', '_')}.csv", index_label="question")
        print("\n" + m); print(t[["details", "sound", "both", "gain", "gain_low", "gain_high"]].astype(float).round(3).to_string(), flush=True)
