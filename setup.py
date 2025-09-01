#!/usr/bin/env python3
"""
Setup script for octree module - A high-performance 3D spatial octree data structure
"""

from setuptools import setup, Extension
import sys
import os

# C++17 compilation flags
cpp_args = ['-std=c++17', '-O2', '-Wall', '-Wextra']
link_args = ['-std=c++17']

# Platform-specific optimizations
if sys.platform == 'darwin':  # macOS
    cpp_args += ['-stdlib=libc++', '-mmacosx-version-min=10.9']
    link_args += ['-stdlib=libc++', '-mmacosx-version-min=10.9']
elif sys.platform.startswith('linux'):  # Linux
    cpp_args += ['-O3', '-march=native']

# Define the extension module
octree_module = Extension(
    'octree',
    sources=['octree.cpp'],
    language='c++',
    extra_compile_args=cpp_args,
    extra_link_args=link_args,
    include_dirs=['.'],
)

setup(
    ext_modules=[octree_module],
    zip_safe=False,
)