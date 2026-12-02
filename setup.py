from setuptools import find_packages
from setuptools import setup

import os

version = "0.5.1.dev0"


def read(*rnames):
    return open(os.path.join(os.path.dirname(__file__), *rnames)).read()


setup(
    name="Products.PasswordStrength",
    version=version,
    description="This Pluggable Authentication Service (PAS) plugin adds a password policy "
    "giving the possibility to define up to 5 regular expressions to validate "
    "a password. Default constrains are length, capital and lower letters, "
    "number and special characters.",
    long_description=(read("README.rst") + "\n\n" + read("CHANGES.rst")),
    # Get more strings from http://www.python.org/pypi?%3Aaction=list_classifiers
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Plugins",
        "Environment :: Web Environment",
        "Framework :: Plone :: 6.2",
        "Framework :: Zope2",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: BSD License",
        "Operating System :: OS Independent",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Zope",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: System :: Systems Administration",
        "Topic :: System :: Systems Administration :: Authentication/Directory",
    ],
    keywords="PAS Plugins Zope password strength",
    author="Dylan Jay",
    author_email="software@pretaweb.com",
    url="https://plone.org/products/passwordstrength",
    license="BSD",
    packages=find_packages("src"),
    package_dir={"": "src"},
    include_package_data=True,
    python_requires=">=3.11,<3.14",
    zip_safe=False,
    install_requires=[
        "plone.api",
        "collective.monkeypatcher",
        "plone.app.users",
        "plone.base",
        "Products.CMFCore",
        "Products.CMFPlone",
        "Products.PluggableAuthService",
        "z3c.jbot",
        "Zope",
    ],
    extras_require={
        "test": [
            "plone.app.robotframework",
            "plone.app.testing",
            "plone.testing",
            "robotsuite",
        ],
    },
    entry_points="""
    # -*- Entry points: -*-
    [z3c.autoinclude.plugin]
    target = plone
    """,
)
