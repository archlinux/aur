#!/bin/bash
# SPDX-FileCopyrightText: 2025 Demitrius Belai <demitriusbelai at gmail dot com>
# SPDX-License-Identifier: 0BSD

export LD_LIBRARY_PATH=/opt/AnycubicSlicerNext/lib:$LD_LIBRARY_PATH

export LD_PRELOAD=/opt/AnycubicSlicerNext/lib/acnext-workbench-fix.so:/opt/AnycubicSlicerNext/lib/acnext-login-render-fix.so

export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json

# Enable WebKit composition from startup and transport frames through shared memory.
export WEBKIT_DISABLE_DMABUF_RENDERER=0
export WEBKIT_DISABLE_COMPOSITING_MODE=0
export WEBKIT_DMABUF_RENDERER_FORCE_SHM=1

exec /opt/AnycubicSlicerNext/usr/bin/AnycubicSlicerNext "$@"
