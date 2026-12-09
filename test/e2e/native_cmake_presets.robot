*** Settings ***
Documentation    Compare Toolbox native preset builds with direct CMake.
Library          lib/native_cmake_presets.py
Suite Setup      Install Cortex Device Pack

*** Test Cases ***
Native Preset Build Matches Direct CMake
    Compare Native Preset Builds

Native CMake Without Presets Uses Configure Options
    Check Legacy Native Build

Native Preset Metadata Validates The Selection
    Check Preset Selection

Native Preset Can Be Shared By Several Contexts
    Check Shared Preset
