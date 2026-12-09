cmake_minimum_required(VERSION 3.27)
project(preset_firmware LANGUAGES C)

add_executable(firmware EXCLUDE_FROM_ALL main.c)
target_link_options(firmware PRIVATE -nostdlib -Wl,-e,main)
set_target_properties(firmware PROPERTIES SUFFIX ".elf")
