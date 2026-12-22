# coding: utf-8

"""
    Yay! API

    No description provided

    Schema version: 4.26.5
    Code generated; DO NOT EDIT

    Do not edit the class manually.
"""  # noqa: E501


from setuptools import setup, find_packages  # noqa: H301

# To install the library, run the following
#
# python setup.py install
#
# prerequisite: setuptools
# http://pypi.python.org/pypi/setuptools
NAME = "yaython"
VERSION = "0.0.1"
PYTHON_REQUIRES = ">= 3.10"
REQUIRES = [
    "urllib3 >= 1.25.3, < 3.0.0",
    "python-dateutil >= 2.8.2",
    "aiohttp >= 3.8.4",
    "aiohttp-retry >= 2.8.3",
    "pydantic >= 2",
    "typing-extensions >= 4.7.1",
    "pillow >= 9.0.0",
]

setup(
    name=NAME,
    version=VERSION,
    description="Yay! API",
    author="Yaython contributors",
    python_requires=PYTHON_REQUIRES,
    url="",
    keywords=["Yay!", "yay-api", "Yay! API"],
    install_requires=REQUIRES,
    packages=find_packages(exclude=["test", "tests"]),
    py_modules=["Yaython"],
    include_package_data=True,
    long_description_content_type='text/markdown',
    long_description="""\
    No description provided
    """,  # noqa: E501
    package_data={"yaython": ["py.typed", "reports/*.json"]},
    entry_points={"console_scripts": ["yaython-report=yaython.reports.__main__:main"]},
)
