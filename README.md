python-deltasigma
=================

## About this fork

[A622266/deltasigma](https://github.com/A622266/deltasigma) is a fork of
[ggventurini/python-deltasigma](https://github.com/ggventurini/python-deltasigma),
the original package by Giuseppe Venturini, whose repository was last pushed to
in March 2022. It includes the work of Yuki Fukuda's earlier fork, followed by
updates for Python 3.12 and recent versions of NumPy, SciPy and Matplotlib.

Yuki Fukuda's fork warned that calculations were sometimes incorrect in "vanilla"
Python and recommended [Anaconda](https://www.anaconda.com/). The specific problem
was not recorded here, so it cannot be confirmed as fixed. The test suite,
including a comparison of the pure Python and CBLAS simulators, passes without
Anaconda (see [Status](#status)).

---

A port of the **MATLAB Delta Sigma Toolbox** based on free software and very little sleep


The **python-deltasigma** is a Python package to *synthesize, simulate, scale
and map to implementable topologies* **delta sigma modulators**.

It aims to provide **a 1:1 Python port** of Richard Schreier's ***excellent***
**[MATLAB Delta Sigma Toolbox](http://www.mathworks.com/matlabcentral/fileexchange/19-delta-sigma-toolbox)**,
the *de facto* standard tool for high-level delta sigma simulation, upon which
it is very heavily based.

***

**Original project homepage:** [python-deltasigma.io](http://python-deltasigma.io)

**Original project documentation:**
[python-deltasigma.readthedocs.io](https://python-deltasigma.readthedocs.io/en/latest/)
(built for version 0.2.2, so it does not reflect later changes)

**Version:** 0.2.6, as set in `setup.py`. This fork is not published on PyPI.

[![Python package](https://github.com/A622266/deltasigma/actions/workflows/python-package.yml/badge.svg)](https://github.com/A622266/deltasigma/actions/workflows/python-package.yml)
[![Python Package using Conda](https://github.com/A622266/deltasigma/actions/workflows/python-package-conda.yml/badge.svg)](https://github.com/A622266/deltasigma/actions/workflows/python-package-conda.yml)
[![BSD 2 clause license](https://img.shields.io/badge/license-BSD-brightgreen.png)](LICENSE)


***

## Status

The fundamental functionality is available and working.

On Linux (x86_64) with Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1 and
Matplotlib 3.11.2, installed with pip, the package test suite gives
**230 passed, 3 skipped** (November 2026).

| Area | State |
|---|---|
| Python 3.12 on Linux | Tested; the version targeted by the CI workflows |
| Other Python versions | Not tested since the compatibility updates |
| Windows and macOS | Not tested |
| CBLAS simulation backend | Working; compiled at install time |
| SciPy BLAS simulation backend | **Not working**: it does not compile on Python 3 |
| Pure Python simulator | Available as a fallback, but much slower |

The 3 skipped tests are those that need the SciPy BLAS backend.

Secondary features such as "native" quadrature modulator support,
PIS calculation or ESL are still work in progress. A list of functions
and files is included in [files.csv](files.csv). Plans made by the original
project are in [the ROADMAP](ROADMAP.md).

## Install

Installing requires **Python 3** (tested with 3.12), **numpy**, **scipy**,
**matplotlib** and **setuptools**.

Installing also compiles the fast CBLAS simulation backend for
`simulateDSM()`, which needs a C compiler and the CBLAS headers and library.
On Debian/Ubuntu:

    sudo apt install build-essential libopenblas-dev

If `cblas.h` is not in a standard location, set the environment variable
`BLAS_H` to the directory containing it. The backend links against OpenBLAS
by default; set `BLAS_LIBS` to link against other libraries instead
(space-separated, e.g. `BLAS_LIBS=cblas`). Installation fails if the backend
cannot be built. Cython and numpy are fetched automatically at build time.

On macOS and Windows, `setup.py` does not search for `cblas.h`, so `BLAS_H`
must be set.

To install this fork directly from GitHub:

    pip install git+https://github.com/A622266/deltasigma.git

or, from the root of a cloned repository:

    pip install .

Note that `pip install deltasigma` installs the original release from the
[Python Package Index (PyPI)](https://pypi.org/project/deltasigma/),
which does not include these changes.

### Extras

Install the **[sphinx](http://sphinx-doc.org/)** package to build the
documentation yourself.

The test suite is run with
**[pytest](https://pypi.org/project/pytest/)**. From the root of a cloned
repository, build the package in place, then run the tests:

    pip install pytest
    pip install -e .
    pytest -v deltasigma

## Documentation


In addition to the notebooks found in the `examples/` directory,
ported from the MATLAB Delta Sigma toolbox:

1. You can find the included
   [package documentation online](http://python-deltasigma.readthedocs.org/en/latest/).

2. The original MATLAB Toolbox provides in-depth documentation, which
   is very useful to understand what the toolbox is capable of. See
   [DSToolbox.pdf](delsig/DSToolbox.pdf)
   and [OnePageStory.pdf](delsig/OnePageStory.pdf)
   (*PDF warning*).

3. The book:

    Richard Schreier, Gabor C. Temes, *Understanding Delta-Sigma Data Converters*,
    ISBN: 978-0-471-46585-0, November 2004, Wiley-IEEE Press

    is probably *the most authoritative resource on the topic*. Chapter 8-9 show
    how to use the MATLAB toolkit and the observations apply also to this Python
    port. Links
    [on amazon](http://www.amazon.com/Understanding-Delta-Sigma-Converters-Richard-Schreier/dp/0471465852),
    [on the Wiley-IEEE press](http://eu.wiley.com/WileyCDA/WileyTitle/productCd-0471465852,miniSiteCd-IEEE2.html).

    *I am not affiliated with neither the sellers nor the authors.*

## How to contribute

Pull requests are welcome. There are only a few *guidelines*, which can be
overridden every time it is reasonable to do so:

* Please try to follow `PEP8`.

* Try to keep the functions signature identical. Parameters with
  `NaN`/`[]` as default values have their default value replaced with
  `None`.

* If a function has a variable number of return values, its Python port
  should implement the maximum number of return values.

### Donations

The original author, Giuseppe Venturini, asked that anyone wishing to support
`python-deltasigma` financially ***donate to cancer research instead.***

## Licensing and copyright notice

All original MATLAB code is Copyright (c) 2009, Richard Schreier.
See the LICENSE file for the licensing terms.

The Python code here provided is a derivative work from the above toolkit and
subject to the same license terms.

This package contains some source code from `pydsm`, also based on the same
MATLAB toolbox. The `pydsm` package is copyright (c) 2012, Sergio Callegari.

When not otherwise specified, the Python code is Copyright 2013, Giuseppe
Venturini and the python-deltasigma contributors.

MATLAB is a registered trademark of The MathWorks, Inc.
