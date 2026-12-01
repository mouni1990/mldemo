from setuptools import find_packages, setup

HYPHEN_E_DOT = "-e ."

def get_requirements(file_path):
    with open(file_path) as f:
        reqs = [line.strip() for line in f if line.strip()]
    if HYPHEN_E_DOT in reqs:
        reqs.remove(HYPHEN_E_DOT)
    return reqs

setup(
    name="mldemo",
    version="0.0.1",
    author="Mounika",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt"),
)
