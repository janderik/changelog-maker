from setuptools import setup, find_packages

setup(
    name="changelog-maker",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "click>=8.0.0",
    ],
    entry_points={
        "console_scripts": [
            "changelog=cli:main",
        ],
    },
    author="janderik",
    description="Automated changelog generator from git history",
    python_requires=">=3.8",
)
