#!/bin/bash
_BLENDER_DIR="/opt/blender-4.5-lts"
export LD_LIBRARY_PATH="${_BLENDER_DIR}/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

# Prevent hardware GPU lockup on Fermi (Nouveau) due to unsupported GL 4.3 SSBO compute shaders
if lsmod | grep -q "^nouveau\b"; then
    if [ -z "$LIBGL_ALWAYS_SOFTWARE" ] && [ "$1" != "--allow-gpu" ]; then
        echo "Error: Blender 4.5+ requires OpenGL 4.3 SSBO compute shaders that cause hardware MMU faults on Fermi (GF10x)." >&2
        echo "To avoid locking the GPU, please use Blender 3.6 LTS, or run via CPU software rasterization:" >&2
        echo "    LIBGL_ALWAYS_SOFTWARE=1 blender-4.5" >&2
        echo "(To bypass this check and force GPU launch anyway, pass --allow-gpu)" >&2
        exit 1
    fi
fi

# Ensure opaque XWayland surface to prevent Wayland EGL visual transparency glitches
if [ -n "$WAYLAND_DISPLAY" ]; then
    export WAYLAND_DISPLAY=""
    export DISPLAY="${DISPLAY:-:0}"
fi

exec "${_BLENDER_DIR}/blender" "$@"

