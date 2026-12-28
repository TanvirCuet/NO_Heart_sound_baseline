# Figure 1: why the labels can be predicted without sound
import sys, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
reg, bmd, out = pd.read_csv(sys.argv[1]), pd.read_csv(sys.argv[2]), sys.argv[3]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
f, (a, b) = plt.subplots(1, 2, figsize=(9, 3), gridspec_kw={"width_ratios": [1, 1.45], "wspace": .25})
t = pd.crosstab(reg["label"], reg["site"]).reindex(index=["N", "AR", "MR", "TR", "ME"], columns=list("APTM"), fill_value=0)
a.imshow(t, cmap="Blues", vmin=0, vmax=125, aspect="auto")
for i in range(t.shape[0]):
    for j in range(t.shape[1]):
        a.text(j, i, t.iat[i, j], ha="center", va="center", color="white" if t.iat[i, j] > 70 else "#191919")
a.set_xticks(range(4), ["Aortic", "Pulm.", "Tricusp.", "Mitral"]); a.set_yticks(range(5), t.index); a.tick_params(length=0)
a.spines[:].set_visible(False); a.set_xlabel("Recording position"); a.set_ylabel("Published label"); a.set_title("(a) Regurgitation dataset: recordings", loc="left", fontsize=9)
p = bmd.drop_duplicates("patient_id"); c = pd.crosstab(p["Age"].astype(str), p["N"]); x = np.arange(len(c))
b.bar(x - .2, c[1], .36, color="#257de0", label="Healthy (21)"); b.bar(x + .2, c[0], .36, color="#f47230", label="Diseased (87)")
for i in range(len(c)):
    for d, k in ((-.2, 1), (.2, 0)):
        if c[k].iat[i]: b.text(i + d, c[k].iat[i] + .4, c[k].iat[i], ha="center", fontsize=8)
b.set_xticks(x, [s.replace("-", "–") for s in c.index]); b.spines[["top", "right"]].set_visible(False); b.set_ylim(0, 31)
b.set_xlabel("Age band (years)"); b.set_ylabel("Patients"); b.legend(frameon=False, loc="upper right", bbox_to_anchor=(1.02, 1.04)); b.set_title("(b) BMD-HS: patients", loc="left", fontsize=9)
f.savefig(out, dpi=300, bbox_inches="tight"); print(t, c, sep="\n")
