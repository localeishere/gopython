# GoPython
Welcome to GoPython!
GoPython is a lightweight Python wrapper for running Golang files inside of Python code, leading to way faster code. GoPython is similar to Cython, a Python wrapper for writing modules in C (like numpy).

While GoPython and Go itself can be slightly slower than Cython, Go offers a huge performance boost of up to 200x faster for certain applications compared to raw Python.

![Speedtest Image](images/speedtest.jpg)

*Image from [Level Up Coding](https://gitconnected.com)*
# How do I use it?
- To install GoPython, install it with the pip command:
```bash
pip install gopythonrunner
```
- GoPython will be reffered to as gp in this section
```py
import gopython as gp
gp.build('file') # Builds file into cache for faster running later on, automatically deletes

gp.keep_cache = True #Keeps cache folder and its contents (Set to False by default, so it will automatically delete after running)

gp.run('original file name passed to build if you built it',['put any','args you want to pass in here.','this will be passed in the same order you put it.'])
```

# Changelog

- Locale 26/12/21 - Merry Christmas <3