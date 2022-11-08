# coding: utf8
"""This module 

© All rights reserved.
Jared Cook

See the LICENSE.TXT file for more details.

Author : Jared Cook
"""
from setuptools import setup, find_packages

VERSION = '0.0.1' 
DESCRIPTION = 'Generates stubs for FreeCAD and PySide2.'
LONG_DESCRIPTION = ''

setup(name="freecad-stub-generator",
      version=VERSION,
      description=DESCRIPTION,
      packages=["freecad_stub_generator"],
      package_dir=find_packages(),
      install_requires=[],
      author="jcook3701",
      author_email="",
      url="",
      license="",

      keywords=['python', 'freecad-stub-generator'],
      classifiers= [
          "Development Status :: 3 - Alpha",
          "Intended Audience :: Developers",
          "Intended Audience :: Education",
          "Programming Language :: Python :: 3",
          "Operating System :: POSIX :: Linux",
      ]
)

