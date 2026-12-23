#!/bin/sh
# Reload the running web servers that have loaded ModSecurity, for pacman's hook. They check their
# configuration first: with a mistake in it, they keep running with the one they have.

set --
for name in nginx angie httpd; do
  # Empty in a chroot, 0 if it isn't running
  pid=$(systemctl show --property=MainPID --value "$name.service" 2>/dev/null)
  [ "${pid:-0}" -gt 0 ] 2>/dev/null || continue
  # libmodsecurity and its connectors, or Apache's mod_security2
  if grep -Eqi '/[^/ ]*mod_?security[^/ ]*\.so' "/proc/$pid/maps"; then
    set -- "$@" "$name.service"
  fi
done

[ $# -gt 0 ] || exit 0
echo "  Reloading $*"
exec /usr/share/libalpm/scripts/systemd-hook reload "$@"
