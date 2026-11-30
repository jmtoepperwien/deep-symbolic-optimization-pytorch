from setuptools import find_packages, setup
import os
import numpy
from Cython.Build import cythonize


required = [
    "pytest",
    "black",
    "flake8",
    "cython",
    "numpy",
    "torch",
    "numba",
    "sympy",
    "pandas",
    "scikit-learn",
    "click",
    "deap",
    "pathos",
    "seaborn",
    "progress",
    "tqdm",
    "commentjson",
    "PyYAML",
    "prettytable",
]

extras = {
    "control": [
        "mpi4py",
        "gym[box2d]==0.15.4",
        "pybullet",
        "stable-baselines[mpi]==2.10.0",
    ],
    "regression": [],
}
extras["all"] = list({item for group in extras.values() for item in group})

setup(
    name="dso",
    version="1.0dev",
    description="Deep symbolic optimization.",
    author="LLNL",
    packages=find_packages(include=["dso", "dso.*"]),
    setup_requires=["numpy", "Cython"],
    ext_modules=cythonize([os.path.join("dso", "cyfunc.pyx")]),
    include_dirs=[numpy.get_include()],
    install_requires=required,
    extras_require=extras,
)
