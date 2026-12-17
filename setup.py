#!/usr/bin/env python
# All project metadata lives in pyproject.toml. This file only declares the C
# extension, because [tool.setuptools.ext-modules] is still experimental.
from setuptools import Extension, setup

setup(
    ext_modules=[
        Extension(
            "cachesim.backend",
            sources=["cachesim/backend.c"],
            depends=["cachesim/backend.h"],
            extra_compile_args=["-std=c99"],
        )
    ],
)
