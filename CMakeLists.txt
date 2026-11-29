cmake_minimum_required(VERSION 3.28)
project(obs_browser_nvidia LANGUAGES C CXX)

find_package(libobs CONFIG REQUIRED)
find_package(obs-frontend-api CONFIG REQUIRED)
find_package(obs-websocket-api CONFIG REQUIRED)
# Match the internal target names used by the upstream browser module.
add_library(OBS::frontend-api ALIAS OBS::obs-frontend-api)
add_library(OBS::websocket-api ALIAS OBS::obs-websocket-api)
find_package(PkgConfig REQUIRED)
pkg_check_modules(Libdrm REQUIRED IMPORTED_TARGET libdrm)
add_library(Libdrm::Libdrm ALIAS PkgConfig::Libdrm)

# The upstream plugin uses this helper when built inside OBS.
function(set_target_properties_obs target)
  # Read positional arguments individually to preserve empty property values.
  math(EXPR last_property "${ARGC} - 2")
  foreach(index RANGE 2 "${last_property}" 2)
    math(EXPR value_index "${index} + 1")
    set_property(TARGET "${target}" PROPERTY "${ARGV${index}}" "${ARGV${value_index}}")
  endforeach()
endfunction()

set(OS_LINUX TRUE)
set(ENABLE_BROWSER ON)
set(OBS_PLUGIN_DESTINATION lib/obs-browser-nvidia)
add_subdirectory(browser)
target_include_directories(obs-browser PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/browser")
target_include_directories(browser-helper PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/browser")
install(TARGETS obs-browser browser-helper
  LIBRARY DESTINATION "${OBS_PLUGIN_DESTINATION}"
  RUNTIME DESTINATION "${OBS_PLUGIN_DESTINATION}")
