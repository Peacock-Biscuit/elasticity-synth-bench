# tests/test_setup.py
"""Smoke tests: confirm the environment and package are set up correctly."""

def test_version():
    import esb

    assert esb.__version__ == "0.1.0"

def test_python_version():
    import sys

    assert sys.version_info >= (3, 12)


def test_package_imports():
    import esb

    assert esb is not None


def test_core_dependencies_import():
    import doubleml
    import linearmodels
    import numpy
    import pandas
    import statsmodels

    assert all([numpy, pandas, statsmodels, linearmodels, doubleml])