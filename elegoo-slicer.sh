#!/bin/sh
# Launcher for the FHS-packaged ElegooSlicer build.
#
# This mirrors the workarounds that upstream applies in its own Linux launcher
# (src/dev-utils/platform/unix/build_linux_image.sh.in), so the Arch package
# behaves like the official AppImage.

DIR=/usr/lib/elegoo-slicer
export LD_LIBRARY_PATH="$DIR${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

# Upstream workaround: ElegooSlicer can segfault when the locale data is not
# what it expects (e.g. on some Arch-based live images).
export LC_ALL=C

# Upstream workaround: on Wayland with a recent NVIDIA driver, force the Mesa
# zink driver to avoid crashes in the WebKitGTK/EGL stack.
if [ "${XDG_SESSION_TYPE:-}" = "wayland" ] && [ "${ZINK_DISABLE_OVERRIDE:-}" != "1" ]; then
    if command -v glxinfo >/dev/null 2>&1; then
        renderer=$(glxinfo 2>/dev/null | sed -n 's/^OpenGL renderer string: //p' | head -n 1)
        case "$renderer" in
            *NVIDIA*|*nvidia*)
                if command -v nvidia-smi >/dev/null 2>&1; then
                    driver=$(nvidia-smi --query-gpu=driver_version --format=csv,noheader 2>/dev/null |
                        head -n 1 | cut -d. -f1)
                    if [ -n "$driver" ] && [ "$driver" -gt 555 ]; then
                        export __GLX_VENDOR_LIBRARY_NAME=mesa
                        export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json
                        export MESA_LOADER_DRIVER_OVERRIDE=zink
                        export GALLIUM_DRIVER=zink
                        export WEBKIT_DISABLE_DMABUF_RENDERER=1
                    fi
                fi
                ;;
        esac
    fi
fi

exec "$DIR/elegoo-slicer" "$@"
