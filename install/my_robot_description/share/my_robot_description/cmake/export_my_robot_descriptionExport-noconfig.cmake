#----------------------------------------------------------------
# Generated CMake target import file.
#----------------------------------------------------------------

# Commands may need to know the format version.
set(CMAKE_IMPORT_FILE_VERSION 1)

# Import target "my_robot_description::straight_line_planner" for configuration ""
set_property(TARGET my_robot_description::straight_line_planner APPEND PROPERTY IMPORTED_CONFIGURATIONS NOCONFIG)
set_target_properties(my_robot_description::straight_line_planner PROPERTIES
  IMPORTED_LOCATION_NOCONFIG "${_IMPORT_PREFIX}/lib/libstraight_line_planner.so"
  IMPORTED_SONAME_NOCONFIG "libstraight_line_planner.so"
  )

list(APPEND _IMPORT_CHECK_TARGETS my_robot_description::straight_line_planner )
list(APPEND _IMPORT_CHECK_FILES_FOR_my_robot_description::straight_line_planner "${_IMPORT_PREFIX}/lib/libstraight_line_planner.so" )

# Commands beyond this point should not need to know the version.
set(CMAKE_IMPORT_FILE_VERSION)
