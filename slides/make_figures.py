"""Write the two backup-slide figures as TikZ, from data exported by the notebook.

Inputs (exported by running the notebook): data/scatter.csv (dataset, gs, pred for the
final system) and data/importance.csv (Random Forest impurity importance, global model).
Outputs: fig-scatter.tex and fig-importance.tex, included by sts-slides.tex.
Run from this folder:  python make_figures.py
"""
import csv
import math

SETS = ["MSRpar", "MSRvid", "SMTeuroparl", "surprise.OnWN", "surprise.SMTnews"]
NICE = {"surprise.OnWN": "OnWN", "surprise.SMTnews": "SMTnews"}
NAMES = {
    "lex_ch2_cos": "Character bigrams, cosine",
    "lex_wn_path": "WordNet path alignment",
    "lex_len_min": "Length of the shorter sentence",
    "lex_wn_wup": "WordNet Wu-Palmer alignment",
    "lex_num_jac": "Number overlap",
    "lex_wn_lin": "WordNet Lin alignment",
    "syn_tag2_cos": "Penn tag bigrams, cosine",
    "lex_len_max": "Length of the longer sentence",
    "lex_ner_jac": "Named entity overlap",
    "syn_pos3_cos": "PoS trigrams, cosine",
}


def pearson(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return sxy / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))


def scatter():
    rows = list(csv.DictReader(open("data/scatter.csv")))
    w, gap = 2.0, 0.55          # panel width and gap in cm, 5 panels fill the text width
    k = w / 5                    # cm per score point
    out = [r"\begin{tikzpicture}[x=1cm, y=1cm]"]
    for i, name in enumerate(SETS):
        x0 = i * (w + gap)
        d = [r for r in rows if r["dataset"] == name]
        gs = [float(r["gs"]) for r in d]
        pr = [float(r["pred"]) for r in d]
        out.append(rf"\draw[rule, line width=0.3pt] ({x0:.2f},0) rectangle ({x0 + w:.2f},{w:.2f});")
        out.append(rf"\draw[faint, line width=0.4pt, dash pattern=on 1.5pt off 1.5pt] ({x0:.2f},0) -- ({x0 + w:.2f},{w:.2f});")
        out.append(rf"\begin{{scope}}[fill=accent, fill opacity=0.22]")
        for g, p in zip(gs, pr):
            out.append(rf"\fill ({x0 + g * k:.3f},{p * k:.3f}) circle (0.022);")
        out.append(r"\end{scope}")
        out.append(rf"\node[anchor=base west, inner sep=0] at ({x0:.2f},{w + 0.45:.2f}) {{{NICE.get(name, name)}}};")
        out.append(rf"\node[anchor=base west, inner sep=0, text=mid] at ({x0:.2f},{w + 0.15:.2f}) {{r = {pearson(gs, pr):.3f}}};")
        for v in (0, 5):
            out.append(rf"\node[anchor=north, text=faint] at ({x0 + v * k:.2f},-0.03) {{{v}}};")
        if i == 0:
            for v in (0, 5):
                out.append(rf"\node[anchor=east, text=faint] at ({x0 - 0.03:.2f},{v * k:.2f}) {{{v}}};")
    out.append(rf"\node[anchor=north, text=mid] at ({(5 * w + 4 * gap) / 2:.2f},-0.3) {{human score}};")
    out.append(rf"\node[anchor=south, rotate=90, text=mid] at (-0.3,{w / 2:.2f}) {{our score}};")
    out.append(r"\end{tikzpicture}")
    open("fig-scatter.tex", "w").write("\n".join(out) + "\n")


def importance():
    rows = list(csv.reader(open("data/importance.csv")))[1:]
    imp = sorted(((n, float(v)) for n, v in rows), key=lambda t: -t[1])[:10]
    scale = 11.5                 # cm per unit of importance
    out = [r"\begin{tikzpicture}[x=1cm, y=1cm]"]
    for i, (n, v) in enumerate(imp):
        y = -i * 0.36
        color = "accent" if i < 2 else "bar"
        out.append(rf"\node[anchor=east] at (-0.1,{y:.2f}) {{{NAMES.get(n, n)}}};")
        out.append(rf"\fill[{color}] (0,{y - 0.1:.2f}) rectangle ({v * scale:.3f},{y + 0.1:.2f});")
        out.append(rf"\node[anchor=west, text=mid] at ({v * scale + 0.05:.3f},{y:.2f}) {{{v:.3f}}};")
    out.append(r"\end{tikzpicture}")
    open("fig-importance.tex", "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    scatter()
    importance()
