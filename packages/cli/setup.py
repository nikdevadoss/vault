from setuptools import setup, find_packages

setup(
    name="vault-cli",
    version="0.1.0",
    packages=find_packages(),  # looks for Python packages, will find 'app'
    install_requires=[
        "requests",
        "typer",
    ],
    entry_points={
        "console_scripts": [
            "vault=app.main:app",  # callable as `vault` in terminal
        ],
    },
)
