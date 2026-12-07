cmake_minimum_required(VERSION 3.27)
project(legacy LANGUAGES NONE)
if(NOT ENABLE_LEGACY)
  message(FATAL_ERROR "Missing legacy configure argument")
endif()
add_custom_target(legacy-image
  COMMAND ${CMAKE_COMMAND} -E touch "${CMAKE_BINARY_DIR}/legacy.bin"
  VERBATIM
)
