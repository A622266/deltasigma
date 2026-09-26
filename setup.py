#!/usr/bin/env python

import os
import sys

import numpy as np
from Cython.Build import cythonize
from setuptools import Extension, setup, find_packages
__version__ = "0.2.6"

def read(fname):
    try:
        with open(os.path.join(os.path.dirname(__file__), fname)) as fp:
            return fp.read()
    except IOError:
        return ""

def blas_include_dirs():
    """Directories holding cblas.h: $BLAS_H, else the usual Linux locations."""
    if "BLAS_H" in os.environ:
        return [os.environ["BLAS_H"]]
    for path in ('/usr/include', '/usr/include/x86_64-linux-gnu',
                 '/usr/include/aarch64-linux-gnu'):
        if os.path.isfile(os.path.join(path, 'cblas.h')):
            return [path]
    sys.exit("error: cannot find 'cblas.h', needed to build the CBLAS "
             "simulation backend. Install the OpenBLAS development package "
             "(e.g. 'apt install libopenblas-dev') or set BLAS_H to the "
             "directory containing it.")

# The CBLAS simulateDSM() backend is required: the build fails rather than
# silently falling back to the slow pure-Python simulator.
extensions = cythonize(
    [Extension('deltasigma._simulateDSM_cblas',
               ['deltasigma/_simulateDSM_cblas.pyx'],
               include_dirs=[np.get_include()] + blas_include_dirs(),
               libraries=os.environ.get("BLAS_LIBS", "openblas").split())],
    compiler_directives={'language_level': 3})

setup(
    name='deltasigma',
    version=__version__,
    packages=find_packages(exclude=['beta']),
    ext_modules=extensions,
    package_data={
      'deltasigma': ['tests/test_data/*.mat', 'tests/test_data/*.txt']
    },
    install_requires=['numpy', 'scipy', 'matplotlib>=3.0.0', 'setuptools'],
    zip_safe=False,
    include_package_data=True,
    author="Giuseppe Venturini and others",
    author_email="giuseppe.g.venturini@ieee.org",
    description="a Python package to synthesize, simulate, scale and map " + \
                "to implementable topologies delta sigma modulators.",
    long_description=''.join([read('pypi_description.rst'), '\n\n',
                              read('CHANGES.rst')]),
    license="BSD",
    keywords="delta sigma modulator simulator",
    url="http://github.com/ggventurini/python-deltasigma",
    test_suite = "deltasigma.tests",
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: BSD License",
        "Operating System :: POSIX",
        "Operating System :: POSIX :: Linux",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: MacOS",
        "Natural Language :: English",
        "Programming Language :: Python :: 3 :: Only",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
    ]
)

