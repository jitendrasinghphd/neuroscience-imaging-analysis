# Neuroscience imaging analysis

**How much can a threshold change an apparent morphology result?**

At a cutoff of **0.14**, the segmentation reached a Dice overlap of **0.897**. Raising the cutoff to 0.20 reduced the skeleton from 921 to 555 pixels on exactly the same image. A change in measured morphology can arise entirely from analysis settings.

![How much can a threshold change an apparent morphology result? Synthetic demonstration.](figure.png)

## Approach

Draw synthetic cell bodies and branching processes. Blur the field and add noise and uneven illumination. Subtract a broad Gaussian background, filter small components and measure overlap with the known mask across ten cutoffs.

[Executed notebook](walkthrough.ipynb) · [Analysis code](analysis.py) · [Tests](test_analysis.py) · [Input](data.csv) · [Output](results.csv)

## Data and assumptions

Seed 88. data.csv is a 256 × 320 matrix of simulated floating-point intensities. The known binary mask is returned by simulate(). Results contain the threshold, Dice overlap, foreground area, skeleton pixel count and number of connected components.

## Reproduce the example

Use Python 3.12 in a virtual environment. Run these commands from the repository root. The script regenerates the example from its source and overwrites the two CSV files and chart.

```bash
python -m pip install -r requirements.txt
python analysis.py
python -m pytest -q test_analysis.py
```

The notebook uses the same functions. Open it with a Jupyter client using that environment. Small numerical differences can occur across platforms.

## Interpretation limits

The cutoff sweep uses one synthetic field. Skeleton pixels are a proxy affected by orientation, segmentation and cell bodies. Validate against independently annotated images before interpreting morphology.

---

[Jitendra Singh, PhD, MBA](https://github.com/jitendrasinghphd) · AI-assisted portfolio example using synthetic data. No employer, patient or proprietary records.
