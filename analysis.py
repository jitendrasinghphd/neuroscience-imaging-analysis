"""Reproduce the synthetic study. Run from the repository root."""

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
    fig.text(0.95, 0.92, "SYNTHETIC DATA", color=GRAY, ha="right", fontsize=10)
    fig.text(0.045, 0.815, title, weight="bold", fontsize=21)
    for ax in (a, b):
        ax.grid(axis="y", color="#e6edf0")
    return fig, a, b


def finish(fig, note):
    fig.text(0.045, 0.032, note, fontsize=10, color=GRAY)
    fig.savefig("figure.png", dpi=135, facecolor="white")
    plt.close(fig)


from skimage import draw, morphology, filters, measure
from scipy.ndimage import gaussian_filter


def simulate():
    rng = np.random.default_rng(88)
    traces = np.zeros((256, 320), bool)
    soma = np.zeros_like(traces)
    for y, x in [(62, 54), (165, 81), (78, 211), (192, 248)]:
        soma[draw.disk((y, x), 10, shape=soma.shape)] = True
        for theta in rng.uniform(0, 2 * np.pi, 6):
            r, c = y, x
            for _ in range(4):
                theta += rng.normal(0, 0.36)
                nr, nc = int(np.clip(r + 13 * np.sin(theta), 1, 254)), int(
                    np.clip(c + 13 * np.cos(theta), 1, 318)
                )
                traces[draw.line(r, c, nr, nc)] = True
                r, c = nr, nc
    truth = soma | morphology.dilation(traces, morphology.disk(1))
    field = gaussian_filter(truth * 0.48 + soma * 0.3, 1.05)
    image = field + rng.normal(0, 0.095, field.shape) + np.linspace(0.05, 0.22, 320)
    return image, truth


def segment(image, threshold):
    contrast = gaussian_filter(image, 0.9) - gaussian_filter(image, 14)
    return morphology.remove_small_objects(contrast > threshold, max_size=19)


def metrics(mask, truth):
    overlap = (mask & truth).sum()
    sk = morphology.skeletonize(mask)
    return {
        "dice": 2 * overlap / max(1, mask.sum() + truth.sum()),
        "positive_pixels": mask.sum(),
        "skeleton_pixels": sk.sum(),
        "components": measure.label(mask).max(),
    }


def run():
    image, truth = simulate()
    pd.DataFrame(image).to_csv("data.csv", index=False)
    res = pd.DataFrame(
        [
            dict(threshold=t, **metrics(segment(image, t), truth))
            for t in np.arange(6, 25, 2) / 100
        ]
    )
    res.to_csv("results.csv", index=False)
    fig, a, b = canvas(
        "06    /    Quantitative imaging",
        "How sensitive are process masks to the threshold?",
    )
    a.grid(False)
    a.imshow(image, cmap="gray", vmin=-0.1, vmax=1)
    a.contour(segment(image, 0.14), levels=[0.5], colors=["#52efd6"], linewidths=0.78)
    a.set(xticks=[], yticks=[], title="Mask at threshold 0.14")
    b.plot(res.threshold, res.dice, "o-", color=SEA)
    b.axvline(0.14, ls=":", color=GRAY)
    b.set(
        title="Agreement with the known mask",
        xlabel="Background-corrected intensity cutoff",
        ylabel="Dice overlap",
        ylim=(0, 1),
    )
    finish(
        fig,
        "Synthetic fluorescence field with uneven illumination  •  Skeleton pixel counts are a morphology proxy, not physical neurite lengths.",
    )
    return res


if __name__ == "__main__":
    print(run().to_string(index=False))
