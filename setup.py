from setuptools import setup, find_packages
from typing import List

def get_requirements(filepath:str)->List[str]:
    with open(filepath) as f:
        requirements = f.readlines()
        requirements = [req.replace("\n","") for req in requirements]

        if "-e ." in requirements:
            requirements.remove("-e .")

        return requirements

setup(
    name="mlproject",
    version="0.0.1",
    author="Shubham",
    author_email="pksrofficial@gmail.com",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=get_requirements("requirements.txt")
)