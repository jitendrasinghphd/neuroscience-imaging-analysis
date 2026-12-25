from analysis import *


def test_overlap():
    im, t = simulate()
    assert metrics(t, t)["dice"] == 1
    assert metrics(~t, t)["dice"] == 0
    assert metrics(segment(im, 0.14), t)["dice"] > 0.7


def test_cutoff():
    im, _ = simulate()
    assert segment(im, 0.10).sum() >= segment(im, 0.20).sum()
    assert not segment(np.ones((80, 80)), 0.1).any()
