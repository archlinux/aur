# Find Qt 6 for the Teuchos QT TPL, in place of the Qt 4 finder shipped by Trilinos
# The Qt 4 components map to Qt 6 as QtCore -> Core, QtGui -> Gui and Widgets, QtXml -> Xml, QtTest -> Test

find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets Xml Test)

tribits_extpkg_create_imported_all_libs_target_and_config_file(QT
  INNER_FIND_PACKAGE_NAME Qt6
  IMPORTED_TARGETS_FOR_ALL_LIBS Qt6::Core Qt6::Gui Qt6::Widgets Qt6::Xml Qt6::Test)

# The generated QTConfig.cmake calls find_dependency(Qt6) without components, which defines no Qt6:: targets
set(_qt_config_file "${${PROJECT_NAME}_BINARY_DIR}/${${PROJECT_NAME}_BUILD_DIR_EXTERNAL_PKGS_DIR}/QT/QTConfig.cmake")
file(READ "${_qt_config_file}" _qt_config_str)
string(REPLACE "find_dependency(Qt6)" "find_dependency(Qt6 COMPONENTS Core Gui Widgets Xml Test)" _qt_config_str "${_qt_config_str}")
file(WRITE "${_qt_config_file}" "${_qt_config_str}")
