#!/bin/sh
# SPDX-FileCopyrightText: 2026 Arch Linux contributors
# SPDX-License-Identifier: 0BSD

_mibdirs=
for _dir in /usr/lib/snmpb-bin/share/snmpb/mibs/*; do
  [ -d "$_dir" ] || continue
  _mibdirs="${_mibdirs:+$_mibdirs:}$_dir"
done
export MIBDIRS="${MIBDIRS:-$_mibdirs}"

exec /usr/lib/snmpb-bin/bin/snmpb "$@"
