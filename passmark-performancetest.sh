#!/bin/sh

# Upstream launcher sets this locale
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8

lib=/usr/lib/passmark-performancetest

# Keep the WebKit sandbox on and let the UI load (webkit-fixes.c);
# let the benchmarks find a font (font-fix.c). webkit-fixes.so stays
# in the app only and must come first.
export LD_PRELOAD="$lib/webkit-fixes.so $lib/font-fix.so"

# Let the disk test find a home folder on RAID, LVM or LUKS
# (see passmark-lsblk.sh)
export PATH="$lib/bin:$PATH"

# The app finds its benchmarks relative to the working directory
cd /opt/passmark-performancetest || exit 1
exec ./PerformanceTest_V12_crossplatform "$@"
