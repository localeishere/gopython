import os

from setuptools import setup

setup(
    name="gopythonrunner",
    version=os.environ.get("PACKAGE_VERSION", "0.1.0"),
    py_modules=["gopython"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)