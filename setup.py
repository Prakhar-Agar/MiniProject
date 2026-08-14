from setuptools import setup, find_packages
from typing import List

HYPEN_E_DOT = '-e .'
def get_requirements(file_path : str) -> List[str]:
    '''
    this function will return the list of requirements
    '''
    with open(file_path) as f:
        requirements = f.read().splitlines()
    if HYPEN_E_DOT in requirements:
        requirements.remove(HYPEN_E_DOT)
    return requirements
setup(
    name="MiniProject",
    version="0.1.0",
    author="Prakhar Agarwal",
    author_email="agarwalprakhar666@gmail.com",
    packages=find_packages(),
    install_requires = get_requirements("requirements.txt")

)