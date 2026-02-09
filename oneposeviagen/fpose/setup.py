# from setuptools import setup, find_packages

# setup(
#     name='fpose',
#     version='0.1',
#     package_dir={'fpose': 'fpose'},                  
#     packages=find_packages(where='fpose', include=['fpose*']),
# )

from setuptools import setup, find_packages

setup(
    name='fpose',
    version='0.1.0',
    packages=find_packages(),  # This will automatically find all packages
    package_dir={'': '.'},      # Look for packages in current directory
    python_requires='>=3.11',
)