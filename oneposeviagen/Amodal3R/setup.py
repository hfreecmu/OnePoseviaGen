# # src/fpose/setup.py
# from setuptools import setup, find_packages

# setup(
#     name='amodal3r',
#     version='0.1',
#     package_dir={'amodal3r': 'amodal3r'},                  
#     packages=find_packages(where='amodal3r', include=['amodal3r*']),
# )

from setuptools import setup, find_packages

setup(
    name='amodal3r',
    version='0.1.0',
    packages=find_packages(),  # This will automatically find all packages
    package_dir={'': '.'},      # Look for packages in current directory
    python_requires='>=3.11',
)