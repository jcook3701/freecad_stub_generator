# freecad-stub-generator project
This project use [mypy.stubgen](https://github.com/python/mypy/blob/master/mypy/stubgen.py) to generate stubs for FreeCAD modules  

# Getting Started: 
1. Clone project repository from Github: ```$ git clone https://github.com/jcook3701/freecad-stubs.git```  
2. Create a virtual Python3 environment with the below command.  
```shell
$ python3 -m venv --system-site-packages venv
```
3. Source the python the newly created python environment.  
```shell
$ source venv/bin/activate
```
4. Install packages from requirements.txt file.  
```shell
$ python3 -m pip install requirements.txt
```
5. Make sure you check your IDE `$HOME/.python3_stubs` for stubs. eg. for vscode/code-oss you can source the included `.env` file that points defaults to the system FreeCAD package.  
```shell
$ source .env
```

# Using Project
1. Source the project environment variable file that contains needed $PATH files for this project.  
```shell
$ source .env
```
2. Source the Python3 environment that was generated in the above, "Getting Started," section.  
```shell
$ source venv/bin/activate
```
3.
```shell
$ python3 freecad_stub_generator/freecad_stub_generator.py
```

# Generating Documentation
1. Run the doxygen command and the documentation will be generated in the docs file.  
```shell
$ doxygen
```
2. Open the following file to view the doxygen auto-generated documentation.  
```shell
$ ./freecad-stub-generator/docs/html/index.html
```

# Context
This stubs generator was developed as part of a FreeCAD community effort to make development 
around FreeCAD easier. See :
* [Type-checked Python](https://forum.freecadweb.org/viewtopic.php?t=49917)
* [Please demonstrate using a remote text editor to substitute the Python editor in FreeCAD](https://forum.freecadweb.org/viewtopic.php?f=8&t=40673)


# Known issues
* Do not generate stubs for some submodules:
    * FreeCAD.flatmesh
* Generated types are mainly not accurate
