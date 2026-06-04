from setuptools import setup, find_packages

setup(
    name="slaop",
    version="2.0.0",
    packages=find_packages(),
    install_requires=[
        "pyyaml>=6.0",
    ],
    python_requires=">=3.9",
    author="Bram van den Elst",
    author_email="bramvdelst@gmail.com",
    description="Universal Session Handoff & Context Lifecycle Manager",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/bramvdelst/slaop",
    license="MIT",
)
