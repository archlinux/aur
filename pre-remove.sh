#!/bin/sh
# pacman sources this script and calls pre_remove only on final removal.
pre_remove() {
    if [ -e /etc/systemd/system/clash-phoenix-service.service ] || [ -e /etc/init.d/clash-phoenix-service ]; then
        /usr/lib/clash-phoenix/clash-phoenix-service-uninstall
    fi
}

# dpkg and rpm execute it directly, including during upgrades.
case "${1:-}" in
    remove|0) pre_remove ;;
esac
