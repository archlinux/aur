#!/bin/sh

# Upstream launcher sets this locale
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8

# Keep the WebKit sandbox on and let the UI load (see webkit-fixes.c)
export LD_PRELOAD=/opt/passmark-performancetest/webkit-fixes.so

# The app finds its benchmarks relative to the working directory
cd /opt/passmark-performancetest || exit 1
exec ./PerformanceTest_V12_crossplatform "$@"
