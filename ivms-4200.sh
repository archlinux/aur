#!/bin/bash

_fail() {
    printf 'ivms-4200: %s\n' "$1" >&2
    if [[ ! -t 2 ]] && command -v notify-send >/dev/null 2>&1; then
        notify-send -u critical -a "iVMS-4200" "iVMS-4200 cannot start" "$1"
    fi
    exit 1
}

for _dir in \
    /opt/ivms-4200/UserData \
    /opt/ivms-4200/iVMS-4200Client/Client/maintain \
    /opt/ivms-4200/iVMS-4200Client/Server/maintain
do
    if [[ ! -d "${_dir}" ]]; then
        _fail "${_dir} does not exist. Run: sudo systemd-tmpfiles --create ivms-4200.conf"
    fi
    if [[ ! -w "${_dir}" ]]; then
        if [[ " $(id -Gn) " == *" ivms-4200 "* ]]; then
            _fail "No write permission to ${_dir} despite being in group 'ivms-4200'. Run: sudo systemd-tmpfiles --create ivms-4200.conf"
        else
            _fail "No write permission to ${_dir}. Add your user to the 'ivms-4200' group and re-login: sudo usermod -aG ivms-4200 \"\$USER\""
        fi
    fi
done

# Isolate bundled Qt 5.9.6 from system Qt 5/6 environment variables that could
# load ABI-incompatible plugins or platform themes.
unset QT_QPA_PLATFORMTHEME QT_STYLE_OVERRIDE QT_PLUGIN_PATH QT_QPA_PLATFORM_PLUGIN_PATH

# Bundled Qt 5.9.6 only provides the XCB platform plugin.
export QT_QPA_PLATFORM=xcb
# libSuperRender.so passes an X11 Display* to legacy eglGetDisplay(); without
# EGL_PLATFORM=x11, Mesa on Wayland sessions defaults to Wayland and crashes in
# wl_proxy_create_wrapper() when dereferencing the X11 Display* as a wl_display*.
export EGL_PLATFORM=x11

cd /opt/ivms-4200/iVMS-4200Client/Client || exit 1
exec ./iVMS-4200.Framework-C "$@"
