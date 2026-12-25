# Neuroscience imaging analysis

**How much does the cutoff change visible TH staining?**

In the displayed control field, **63.4%** of pixels met a green-channel cutoff of 32. At 128, that fraction fell to **4.9%**. A single cutoff can obscure how strongly the display affects the measurement.

![How much does the cutoff change visible TH staining?](figure.png)

[Notebook](walkthrough.ipynb) · [Analysis](analysis.py) · [Tests](test_analysis.py) · [Input](data.csv) · [Results](results.csv)

## Study Data

Singh, Tiwari, Sharma & Shukla (2026), [Astrocytic mitochondria restore neuronal bioenergetics and function in Parkinson disease models](https://doi.org/10.1016/j.isci.2026.118138), *iScience* 29, 118138. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Derived from the five TH panels in Figure 7A. Each column records a histogram of 90,400 display pixels. In publication order the fields show control, lesion alone, lesion plus mitochondria, lesion plus the mdivi-1 condition and the combination.

## Method

Render PDF page 13 including the cover at 3,440 pixels high. Use the [extraction script](extract.py) to count green values inside a fixed 452 × 200 rectangle per panel excluding labels and scale bars. Sum the histogram from each threshold to 255 and divide by the pixel count. To regenerate the input with Poppler installed, run `python extract.py article.pdf` on the cover-inclusive publisher PDF.

## Interpretation

These are selected, rendered fields. Compression, display settings and crop choice affect the results. This analysis cannot reproduce Figure 7B, estimate brain-level variation or test treatment efficacy.

## Reproduce the analysis

Use Python 3.12 in a virtual environment from the repository root. The included data are sufficient to regenerate results.csv and figure.png.

```bash
python -m pip install -r requirements.txt
python analysis.py
python -m pytest -q test_analysis.py
```

The executed notebook uses the same analysis. Small numerical differences can occur across platforms.

---

[Jitendra Singh, PhD, MBA](https://github.com/jitendrasinghphd) · AI-assisted portfolio analysis of published material.
