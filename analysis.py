"""Reproduce the study analysis. Run from the repository root."""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, SEA, GOLD, RED, GRAY = "#142f49", "#007f78", "#c77b17", "#bd4961", "#637789"


def canvas(kicker, title):
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 11,
            "text.color": INK,
            "axes.labelcolor": INK,
            "axes.titleweight": "bold",
            "axes.titlecolor": INK,
            "axes.titlepad": 14,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": "#c7d4dc",
            "xtick.color": GRAY,
            "ytick.color": GRAY,
            "axes.axisbelow": True,
        }
    )
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 6))
    fig.subplots_adjust(left=0.093, right=0.95, top=0.70, bottom=0.18, wspace=0.33)
    fig.text(0.045, 0.92, kicker.upper(), color=SEA, weight="bold", fontsize=11)
    fig.text(0.95, 0.92, "STUDY DATA", color=GRAY, ha="right", fontsize=10)
    fig.text(0.045, 0.815, title, weight="bold", fontsize=21)
    for ax in (a, b):
        ax.grid(axis="y", color="#e6edf0")
    return fig, a, b


def finish(fig, note):
    fig.text(0.045, 0.032, note, fontsize=10, color=GRAY)
    fig.savefig("figure.png", dpi=135, facecolor="white")
    plt.close(fig)


def fractions(x):
    return x.iloc[::-1].cumsum().iloc[::-1].div(x.sum()) * 100


def run():
    x = pd.read_csv("data.csv", index_col=0)
    r = fractions(x)
    r.to_csv("results.csv")
    fig, a, b = canvas(
        "06    /    Neuroscience imaging",
        "Threshold sensitivity in published TH images",
    )
    for k, c in zip(r, [INK, RED, SEA, GOLD, "#8373ab"]):
        a.plot(r.index, r[k], label=k, c=c, lw=2)
    a.set(
        xlabel="Green channel threshold",
        ylabel="Pixels at or above cutoff (%)",
        title="One displayed field per condition",
    )
    a.legend(frameon=False)
    b.bar(r.columns, r.loc[64], color=[INK, RED, SEA, GOLD, "#8373ab"])
    b.set(title="Example cutoff of 64 / 255", ylabel="Area fraction (%)")
    finish(
        fig,
        "Singh et al. / iScience 2026, Fig. 7A    •    Display intensity only. These values cannot estimate biological effects or replicate-level variation.",
    )
    return r


if __name__ == "__main__":
    print(run().head())
