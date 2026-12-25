"""Process the cover-inclusive publisher PDF using Poppler."""

import subprocess, sys
from tempfile import TemporaryDirectory
from pathlib import Path
import numpy as np
import pandas as pd
from matplotlib.image import imread

with TemporaryDirectory() as tmp:
    dest = str(Path(tmp) / "page")
    subprocess.run(
        [
            "pdftoppm",
            "-scale-to",
            "3440",
            "-f",
            "13",
            "-l",
            "13",
            "-singlefile",
            "-png",
            sys.argv[1],
            dest,
        ],
        check=True,
    )
    p = imread(dest + ".png")
    assert p.shape[:2] == (3440, 2650), p.shape
    fields = {}
    for name, y in zip(
        ["Control", "Lesion", "Mito", "Mdivi", "Both"], [118, 192, 266, 339, 413]
    ):
        g = p[4 * (y + 12) : 4 * (y + 62), 4 * 352 : 4 * 465, 1]
        fields[name] = np.bincount(np.rint(255 * g).astype(int).ravel(), minlength=256)
    pd.DataFrame(fields).to_csv("data.csv", index_label="green")
