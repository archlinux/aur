#!/bin/sh
APP_DIR="/opt/strata-gfx803"
INSTALL_DIR="${APP_DIR}/install"

if [ ! -d "${INSTALL_DIR}" ] || [ ! -w "${INSTALL_DIR}" ]; then
    printf 'strata-gfx803: %s is not writable by current user.\n' "${INSTALL_DIR}" >&2
    printf 'Run: sudo usermod -aG strata "$USER"  (then log out and back in)\n' >&2
    exit 1
fi

umask 0002

for name in start-strata-ui.sh start-strata.sh strata-launcher.sh strata-ui strata; do
    if [ -f "${APP_DIR}/${name}" ] && [ -x "${APP_DIR}/${name}" ]; then
        exec "${APP_DIR}/${name}" "$@"
    fi
done

printf 'strata-gfx803: no launcher found in %s\n' "${APP_DIR}" >&2
exit 1
