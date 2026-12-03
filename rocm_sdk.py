# SPDX-License-Identifier: MIT
# Bridge AMD's torch 2.15+rocm10.2 wheels to the system ROCm 10.2 stack.
#
# AMD's torch wheels call `rocm_sdk.initialize_process()` at import time. The
# upstream rocm_sdk ships 1.1 GiB of bundled .so libraries, duplicating what
# Arch already provides in /opt/rocm via rocm-gfx90a-bin 10.2. This shim
# resolves the same short-names against the system ROCm instead, so no
# duplicate libraries are installed. Verified: torch 2.15.0+rocm10.2.0 imports
# and reports hip 7.17 with this shim on an Arch ROCm 10.2 system.
__version__ = "10.2.0"

import ctypes
import glob
import os

_LIBDIR = "/opt/rocm/lib"
_HANDLES = {}


def find_libraries(shortname):
    for pattern in ("lib%s.so*" % shortname, shortname):
        for path in sorted(glob.glob(os.path.join(_LIBDIR, pattern))):
            if path.endswith(".so") or ".so." in path:
                return [path]
    return []


def preload_libraries(*shortnames, rtld_global=True):
    mode = ctypes.RTLD_GLOBAL if rtld_global else ctypes.RTLD_LOCAL
    for name in shortnames:
        paths = find_libraries(name)
        if paths and name not in _HANDLES:
            _HANDLES[name] = ctypes.CDLL(paths[0], mode=mode)


def initialize_process(*, preload_shortnames=None, check_version=None, **kwargs):
    if preload_shortnames:
        preload_libraries(*preload_shortnames)
