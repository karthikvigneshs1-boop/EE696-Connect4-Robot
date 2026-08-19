# generated from ament/cmake/core/templates/nameConfig.cmake.in

# prevent multiple inclusion
if(_ros_c4arm_CONFIG_INCLUDED)
  # ensure to keep the found flag the same
  if(NOT DEFINED ros_c4arm_FOUND)
    # explicitly set it to FALSE, otherwise CMake will set it to TRUE
    set(ros_c4arm_FOUND FALSE)
  elseif(NOT ros_c4arm_FOUND)
    # use separate condition to avoid uninitialized variable warning
    set(ros_c4arm_FOUND FALSE)
  endif()
  return()
endif()
set(_ros_c4arm_CONFIG_INCLUDED TRUE)

# output package information
if(NOT ros_c4arm_FIND_QUIETLY)
  message(STATUS "Found ros_c4arm: 0.1.0 (${ros_c4arm_DIR})")
endif()

# warn when using a deprecated package
if(NOT "" STREQUAL "")
  set(_msg "Package 'ros_c4arm' is deprecated")
  # append custom deprecation text if available
  if(NOT "" STREQUAL "TRUE")
    set(_msg "${_msg} ()")
  endif()
  # optionally quiet the deprecation message
  if(NOT ${ros_c4arm_DEPRECATED_QUIET})
    message(DEPRECATION "${_msg}")
  endif()
endif()

# flag package as ament-based to distinguish it after being find_package()-ed
set(ros_c4arm_FOUND_AMENT_PACKAGE TRUE)

# include all config extra files
set(_extras "")
foreach(_extra ${_extras})
  include("${ros_c4arm_DIR}/${_extra}")
endforeach()
