# # src/fpose/setup.py
# from setuptools import setup, find_packages

# setup(
#     name='trellis',
#     version='0.1',
#     package_dir={'trellis': 'trellis'},                  
#     packages=find_packages(where='trellis', include=['trellis*']),
# )

from setuptools import setup, find_packages

setup(
    name='trellis',
    version='0.1.0',
    packages=find_packages(),  # This will automatically find all packages
    package_dir={'': '.'},      # Look for packages in current directory
    python_requires='>=3.11',
)