cmake_minimum_required(VERSION 3.24)
project(CpisCaretFix LANGUAGES C CXX)

find_package(X11 REQUIRED COMPONENTS Xrandr)
find_package(Qt6 REQUIRED COMPONENTS Core DBus Qml Widgets)
find_package(KF6Config REQUIRED)
find_package(KF6WindowSystem REQUIRED)

add_executable(position position.c)
target_link_libraries(position PRIVATE X11::X11 X11::Xrandr)

add_library(cpiswaylandanchor MODULE caretprobe.cpp)
set_target_properties(cpiswaylandanchor PROPERTIES AUTOMOC ON CXX_STANDARD 23 CXX_STANDARD_REQUIRED ON)
target_include_directories(cpiswaylandanchor PRIVATE /usr/include/kwin)
target_link_libraries(cpiswaylandanchor PRIVATE Qt6::Core Qt6::DBus Qt6::Qml Qt6::Widgets
    KF6::ConfigCore KF6::WindowSystem /usr/lib/libkwin.so)

install(TARGETS position RUNTIME DESTINATION lib/fcitx5-sogou-caret-fix)
install(TARGETS cpiswaylandanchor LIBRARY DESTINATION lib/fcitx5-sogou-caret-fix/probe)
