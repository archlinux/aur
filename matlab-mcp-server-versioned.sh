#!/bin/sh

exec /usr/lib/matlab-@@MATLAB_RELEASE_LOWERCASE@@-mcp-server/matlab-mcp-server --disable-telemetry --matlab-root=@@MATLAB_ROOT@@/@@MATLAB_RELEASE@@ "$@"
