# Figure 2: sound-only AUROC of three sound models. Run from the package's main folder.
import sys, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1] if len(sys.argv) > 1 else "figure2.png"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
s = pd.read_csv("results/exploratory_stronger_model.csv", index_col=[0, 1]); m = pd.read_csv("results/exploratory_murmur_check.csv", index_col=0)
P = [("(a) Case study:\nregurgitation", s.loc["Case study: valve leak"]), ("(b) BMD-HS:\nhealthy or diseased", s.loc["BMD-HS: healthy or diseased"]),
     ("(c) BMD-HS: mitral\nregurgitation or other", s.loc["BMD-HS: mitral leak or other disease"]), ("(d) CirCor:\nabnormal outcome", s.loc["CirCor: abnormal outcome"]), ("(e) CirCor:\nmurmur", m)]
L = {"14 simple measurements": ("#f47230", "s", "14 measurements"), "YAMNet": ("#257de0", "o", "YAMNet"), "YAMNet, 4x faster": ("#00b894", "D", "YAMNet, 4× faster")}
f, ax = plt.subplots(1, 5, figsize=(10.5, 2.6), sharey=True)
for x, (t, d) in zip(ax, P):
    x.axvline(.5, color="#777777", lw=1, ls="--"); x.axvline(d.details.iloc[0], color="#191919", lw=2)
    for i, (k, (c, mk, _)) in enumerate(L.items()):
        r = d.loc[k]; x.errorbar(r.sound, 2 - i, xerr=[[r.sound - r.sound_low], [r.sound_high - r.sound]], fmt=mk, color=c, ms=6, lw=1.8)
    x.set_title(t, loc="left", fontsize=9); x.set_xlim(.3, 1.02); x.set_ylim(-.6, 2.6); x.set_xticks([.4, .6, .8, 1]); x.set_yticks([2, 1, 0], [v[2] for v in L.values()])
    x.spines[["top", "right", "left"]].set_visible(False); x.tick_params(axis="y", length=0)
ax[2].set_xlabel("Sound-only AUROC"); f.tight_layout(); f.savefig(out, dpi=300, bbox_inches="tight")
