#!/bin/bash

JAVA=$(command -v java)
JAR_FILE="/usr/share/java/vdr-channeleditor/vdr-channeleditor.jar"

if [ -z "$JAVA" ]; then
	printf "ERROR: JAVA is not available.\n"
	exit 1
fi

if [ ! -f "$JAR_FILE" ]; then
	printf 'ERROR: %s not found.\n' "$JAR_FILE"
	exit 1
fi

declare -a JAVA_OPTS=()

# Optional -D parameters
while [ $# -gt 0 ]; do
	case "$1" in
		-D*)
			JAVA_OPTS+=("$1")
			shift
			;;
		*)
			break
			;;
	esac
done

# Auto-detect HiDPI scaling unless explicitly configured
if [[ " ${JAVA_OPTS[*]} ${_JAVA_OPTIONS:-} ${JAVA_TOOL_OPTIONS:-} " != *" -Dsun.java2d.uiScale="* ]]; then
	UI_SCALE=""
	for val in "${QT_SCALE_FACTOR:-}" "${GDK_SCALE:-}"; do
		if [ -n "$val" ]; then
			UI_SCALE=$(LC_ALL=C awk -v v="$val" 'BEGIN { s = int(v + 0.75); if (s > 1) print s }')
			[ -n "$UI_SCALE" ] && break
		fi
	done

	if [ -z "$UI_SCALE" ] && command -v xrdb >/dev/null 2>&1; then
		DPI=$(xrdb -query 2>/dev/null | LC_ALL=C awk '/^Xft\.dpi:/ { print $2; exit }')
		if [ -n "$DPI" ]; then
			UI_SCALE=$(LC_ALL=C awk -v d="$DPI" 'BEGIN { s = int((d / 96) + 0.75); if (s > 1) print s }')
		fi
	fi

	if [ -n "$UI_SCALE" ]; then
		JAVA_OPTS+=("-Dsun.java2d.uiScale=$UI_SCALE")
	fi
fi

exec "$JAVA" "${JAVA_OPTS[@]}" -jar "$JAR_FILE" "$@"
