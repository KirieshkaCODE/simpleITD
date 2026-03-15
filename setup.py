from setuptools import setup, find_packages

setup(
    name='simpleITD',
    version='1.0.0',
    packages=find_packages(),
    install_requires=['requests'],
    author='KirieshkaCODE',
    description='Python client for itd.com API',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/KirieshkaCODE/simpleITD',
)
