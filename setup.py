from setuptools import setup, find_packages

setup(
    name="ai-text-analyzer",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "vaderSentiment",
        "scikit-learn"
    ],
    entry_points={
        "console_scripts": [
            "ai-analyze=cli:main"
        ]
    }
)

