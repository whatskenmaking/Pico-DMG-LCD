#!/bin/bash
# This script builds the project using CMake and Make
# It assumes that the build directory is named 'build'  

# Run rm to remove the existing build directory without prompting
# check if the build directory exists and remove it
if [ -d "build" ]; then
    echo "Removing existing build directory..." 
    rm -rf build
fi

mkdir build
cd build
cmake ..
make