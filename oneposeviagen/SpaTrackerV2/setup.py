# # src/fpose/setup.py
# from setuptools import setup, find_packages

# setup(
#     name='models',
#     version='0.1',
#     package_dir={'models': 'models'},                  
#     packages=find_packages(where='models', include=['models*']),
# )

# oneposeviagen/SpaTrackerV2/setup.py
from setuptools import setup, find_packages

setup(
    name='spatrackerv2',
    version='0.1',
    packages=find_packages(),  # This will find all packages including 'models'
    package_dir={'': '.'},      # Look for packages in current directory
)

# from setuptools import setup, find_packages

# setup(
#     name="models",
#     version="0.1",
#     packages=find_packages(include=["models", "models.*"]),
# )