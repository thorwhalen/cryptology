"""Figures for the chapter AI as a codebreaker: the experiment's three tables, as heat maps.

Writes figures/ai-*.png from experiments/llm-cryptanalysis/book.csv, which
``python run.py summarize`` makes there (one model configuration per model and setup,
``BOOK_ROWS`` in run.py). Re-run from anywhere:
``python guides/scripts/fig_ai_experiment.py``. Needs only matplotlib.

The experiment is a cube: model x setup x cipher, each cell broken (solved in most of its trials) or not. Each figure folds
one dimension away by counting solves over it, so a cell says "how many of these were
solved". A cell where some trials are missing shows "solved/tried".
"""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path(__file__).resolve().parents[2]
CUBE = ROOT / "experiments" / "llm-cryptanalysis" / "book.csv"
OUT = ROOT / "guides" / "figures"
DPI = 200
WIDTH = 8.0  # inches: 8 x 200 dpi = 1600 px, as the other figures

SETUPS = {
    "bare": "Bare",
    "vocab": "With the\nright words",
    "tools": "With\ntools",
    "tools_cribs": "With tools\nand cribs",
}
CIPHERS = {
    "caesar": "Caesar",
    "rot13": "ROT13",
    "atbash": "Atbash",
    "reversed": "Reversed",
    "caesar_blocks": "Caesar in blocks",
    "railfence": "Rail fence",
    "vigenere": "Vigenère",
    "substitution": "Substitution",
    "columnar": "Columnar",
    "vigenere_blocks": "Vigenère in blocks",
    "substitution_blocks": "Substitution in blocks",
}
# One hue, light to dark (the dataviz reference blue ramp), from "none solved" to "all solved".
RAMP = LinearSegmentedColormap.from_list(
    "solved", ["#f2f7fe", "#cce3fd", "#84b9f3", "#338ced", "#2370cd", "#0f4a96", "#0e3d7e"]
)
INK, PAPER, MISSING = "#1f2328", "#ffffff", "#e6e6e6"

plt.rcParams.update({
    "font.size": 13,
    "axes.titlesize": 16,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
})  # fmt: skip


def load_cube(path=CUBE):
    """{(model, setup, cipher): broken (solved in most trials)} and the models in the CSV's order."""
    cube, models = {}, []
    with path.open() as f:
        for row in csv.DictReader(f):
            cube[row["model"], row["setup"], row["cipher"]] = row["broken"] == "1"
            if row["model"] not in models:
                models.append(row["model"])
    return cube, models


def fold(cube, rows, cols, key, over):
    """{(row, col): (solved, tried)}, counting over the folded dimension."""
    out = defaultdict(lambda: (0, 0))
    for r in rows:
        for c in cols:
            hits = [cube[k] for o in over if (k := key(r, c, o)) in cube]
            out[r, c] = (sum(hits), len(hits))
    return out


def heatmap(counts, rows, cols, *, row_labels, col_labels, full, path, height, rotate=False):
    """One grid of counts, shaded by the share solved. No title: the chapter's text names it."""
    fig, ax = plt.subplots(figsize=(WIDTH, height))
    for i, r in enumerate(rows):
        for j, c in enumerate(cols):
            solved, tried = counts[r, c]
            share = solved / tried if tried else None
            face = RAMP(share) if tried else MISSING
            ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=face, edgecolor=PAPER, linewidth=2))
            text = "" if not tried else (f"{solved}" if tried == full else f"{solved}/{tried}")
            ink = PAPER if share is not None and share > 0.55 else INK
            ax.text(j + 0.5, i + 0.5, text, ha="center", va="center", color=ink,
                    fontsize=15 if tried == full else 12, fontweight="bold")  # fmt: skip
    ax.set_xlim(0, len(cols))
    ax.set_ylim(len(rows), 0)
    ax.set_xticks([j + 0.5 for j in range(len(cols))])
    ax.set_yticks([i + 0.5 for i in range(len(rows))])
    ax.set_yticklabels(row_labels)
    if rotate:
        ax.set_xticklabels(col_labels, rotation=50, ha="left", rotation_mode="anchor")
    else:
        ax.set_xticklabels(col_labels)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    for side in ax.spines.values():
        side.set_visible(False)
    fig.tight_layout()
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    print(f"wrote {path.relative_to(ROOT)}")


def main():
    cube, models = load_cube()
    setups, ciphers = list(SETUPS), list(CIPHERS)
    by = lambda m, s, c: (m, s, c)  # noqa: E731
    heatmap(
        fold(cube, models, setups, by, ciphers), models, setups,
        row_labels=models, col_labels=list(SETUPS.values()), full=len(ciphers),
        path=OUT / "ai-models-by-setup.png", height=5.4,
    )  # fmt: skip
    heatmap(
        fold(cube, ciphers, setups, lambda c, s, m: (m, s, c), models), ciphers, setups,
        row_labels=list(CIPHERS.values()), col_labels=list(SETUPS.values()), full=len(models),
        path=OUT / "ai-ciphers-by-setup.png",
        height=6.6,
    )  # fmt: skip
    short = [m.replace(", thinking a little", "").replace(" (small, open)", "") for m in models]
    heatmap(
        fold(cube, models, ciphers, lambda m, c, s: (m, s, c), setups), models, ciphers,
        row_labels=short, col_labels=list(CIPHERS.values()), full=len(setups),
        path=OUT / "ai-models-by-cipher.png",
        height=6.2, rotate=True,
    )  # fmt: skip


if __name__ == "__main__":
    main()
