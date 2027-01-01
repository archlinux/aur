#!/bin/sh
APP_DIR="/opt/strata-gfx803"

for name in start-strata-ui.sh start-strata.sh strata-launcher.sh strata-ui strata; do
    if [ -f "${APP_DIR}/${name}" ] && [ -x "${APP_DIR}/${name}" ]; then
        exec "${APP_DIR}/${name}" "$@"
    fi
done

printf 'strata-gfx803: no launcher found in %s\n' "${APP_DIR}" >&2
exit 1
