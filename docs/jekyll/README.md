# freecad-stub-generator (Python3)


## Overview
__Description:__ This project is intended to generate FreeCAD and PySide2 stubs for Python3.  

This project uses [mypy.stubgen](https://github.com/python/mypy/blob/master/mypy/stubgen.py) to generate stubs for FreeCAD modules and sub-modules.  

## Project Initialization:
1. Clone project repository from GitHub: ```$ git clone git@github.com:jcook3701/freecad_stub_generator.git```  
2. Create a virtual Python3 environment with the below command.  
```shell
$ python3 -m venv --system-site-packages .venv
```
3.
``` shell
$ pip install --upgrade pip setuptools wheel
```
4. 
``` shell
$ pip install -e ".[dev]"
```
5.
``` shell
$ 
```


3. Source the python the newly created python environment.  
```shell
$ source .venv/bin/activate
```
4. Install packages from requirements.txt file.  
```shell
$ python3 -m pip install -r requirements.txt
```
5. Make sure you check your IDE `$HOME/.python3_stubs` for stubs. eg. for vscode/code-oss you can source the included `.env` file that points defaults to the system FreeCAD package.  
```shell
$ source .env
```

## Project Utilization:
1. Source the project environment variable file that contains needed ```$PATH``` files for this project.  
```shell
$ source .env
```
2. Source the Python3 environment that was generated in the above, [Project Initialization](#project-initialization), section.  

```shell
$ source venv/bin/activate
```
3. Finally, run the project using the sourced environment.  
```shell
$ python3 freecad_stub_generator/freecad_stub_generator.py
```

## Generating Documentation:
1. Run the doxygen command and the documentation will be generated in the docs file.  
```shell
$ doxygen
```
2. Open the following file to view the doxygen auto-generated documentation.  
```shell
$ ./freecad-stub-generator/docs/html/index.html
```

## Context
This stubs generator was inspired by the following projects:  
* [freecad-stubs](https://github.com/CyrilWaechter/freecad-stubs)  
* [freecad-python-stubs](https://github.com/Vanuan/freecad-python-stubs)  

## Known issues
* Does not generate stubs for the following sub-modules:
    * FreeCAD.flatmesh
