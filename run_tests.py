#!/usr/bin/env python3
import unittest
import sys
import os
import platform

def main():
    """
    Finds the compiled extension module, adds it to the path, and runs tests.
    """
    # Find the project root by looking for pyproject.toml
    project_root = os.path.dirname(os.path.abspath(__file__))
    
    # Determine the build directory path based on OS and Python version
    build_dir = os.path.join(project_root, 'build')
    lib_dir = None

    if os.path.exists(build_dir):
        for d in os.listdir(build_dir):
            if d.startswith('lib.'):
                lib_dir = os.path.join(build_dir, d)
                break

    if lib_dir and os.path.exists(lib_dir):
        print(f"Found library directory: {lib_dir}")
        sys.path.insert(0, lib_dir)
    else:
        print("Could not find the build/lib.* directory.")
        print("Please build the project first, e.g., by running 'python3 setup.py build'")
        sys.exit(1)

    # Discover and run tests
    loader = unittest.TestLoader()
    suite = loader.discover(os.path.join(project_root, 'tests'))
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    if result.wasSuccessful():
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == '__main__':
    main()