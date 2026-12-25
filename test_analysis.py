import pytest
from analysis import *

x = pd.read_csv("data.csv")
r = pd.read_csv("results.csv")


def test_0():
    assert x.iloc[:, 1:].sum().eq(90400).all()


def test_1():
    assert r.iloc[:, 1:].diff().dropna().le(0).all().all()


def test_2():
    assert np.allclose(fractions(x.set_index("green")).loc[64], r.iloc[64, 1:])
