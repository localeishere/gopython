import os

from setuptools import setup

setup(
    name="gopythonrunner",
    version=os.environ.get("PACKAGE_VERSION", "0.1.0"),
    py_modules=["gopython"],
)
