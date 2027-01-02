#!/bin/sh
# Detect the desktop display scale for the X11/XWayland Qt client and print
# a QT_SCALE_FACTOR value.  Print nothing when Qt scaling was set explicitly
# or when no reliable scale source is available.
#
# QCEF/CEF only run through xcb (X11/XWayland), and Qt 5 does not apply the
# Plasma/GNOME display scale on xcb by default.  QCEF derives both the CEF
# window geometry and its page zoom from Qt's devicePixelRatioF(), so Qt and
# CEF must agree on one scale factor.  Bridging the desktop scale into
# QT_SCALE_FACTOR keeps Qt and QCEF coherent without forcing a CEF-only
# --force-device-scale-factor (which leaves Qt at 1 and breaks fixed-size
# windows such as the login dialog).
#
# Explicit Qt scaling always wins:
#   QT_SCALE_FACTOR, QT_SCREEN_SCALE_FACTORS, QT_AUTO_SCREEN_SCALE_FACTOR
# Set NCM_QT_SCALE_DEBUG=1 on stderr for diagnostics.
#
# The factor must be the X11/XWayland coordinate scale (Xft.dpi / 96), not the
# desktop's logical fractional scale: the client and QCEF live in the X11
# coordinate space.  For example, GNOME 51 on a 1.25-scaled monitor runs
# XWayland at scale 2 (X screen 4096x2560, Xft.dpi=192); using 1.25 there makes
# the window shrink to 1.25*0.625 of the intended physical size.
set -u

debug() {
    if [ "${NCM_QT_SCALE_DEBUG:-0}" = 1 ]; then
        printf 'qt-scale-detect: %s\n' "$*" >&2
    fi
}

if [ -n "${QT_SCALE_FACTOR:-}" ] || [ -n "${QT_SCREEN_SCALE_FACTORS:-}" ] ||
   [ -n "${QT_AUTO_SCREEN_SCALE_FACTOR:-}" ]; then
    debug 'explicit Qt scaling environment present; not overriding'
    exit 0
fi

platform=${QT_QPA_PLATFORM:-xcb}
case "$platform" in
    xcb*|XCB*) ;;
    *) debug "platform '$platform' is not xcb; skipping"; exit 0 ;;
esac

if [ -z "${DISPLAY:-}" ]; then
    debug 'DISPLAY is unset; skipping'
    exit 0
fi

normalize() {
    LC_ALL=C awk -v s="${1:-}" 'BEGIN {
        sub(/^[ \t\r\n]+/, "", s)
        sub(/[ \t\r\n]+$/, "", s)
        if (s !~ /^[0-9]+([.][0-9]+)?$/ || s + 0 <= 0 || s + 0 > 8) exit 1
        printf "%.6g\n", s + 0
    }'
}

run_limited() {
    if command -v timeout >/dev/null 2>&1; then
        timeout 1 "$@"
    else
        "$@"
    fi
}

# --- Plasma ---
kde_xwayland_scale() {
    for tool in kreadconfig6 kreadconfig5; do
        command -v "$tool" >/dev/null 2>&1 || continue
        value=$("$tool" --file kwinrc --group Xwayland --key Scale 2>/dev/null) || value=
        if [ -n "$value" ]; then
            printf '%s\n' "$value"
            return 0
        fi
    done
    return 1
}

kde_kscreen_scale() {
    command -v kscreen-doctor >/dev/null 2>&1 || return 1
    out=$(LC_ALL=C run_limited kscreen-doctor -o 2>/dev/null) || out=
    [ -n "$out" ] || return 1
    printf '%s\n' "$out" | LC_ALL=C awk '
        function flush() {
            if (seen && enabled && scale != "") {
                if (primary == "" && priority == 1) primary = scale
                if (first == "") first = scale
                if (max == "" || scale + 0 > max + 0) max = scale
            }
        }
        /^Output:/ {
            flush()
            seen = 1
            scale = ""; priority = ""
            enabled = ($0 ~ /disabled/) ? 0 : 1
            if (match($0, /priority [0-9]+/)) {
                priority = substr($0, RSTART + 9, RLENGTH - 9)
            }
            next
        }
        /^[ \t]*Scale:/ {
            scale = $2
            next
        }
        /^[ \t]*priority [0-9]+/ {
            priority = $2
            next
        }
        /^[ \t]*disabled([ \t]|$)/ {
            enabled = 0
            next
        }
        /^[ \t]*enabled([ \t]|$)/ {
            enabled = 1
            next
        }
        END {
            flush()
            if (primary != "") print primary
            else if (first != "") print first
            else if (max != "") print max
        }
    '
}

kde_kdeglobals_scale() {
    for tool in kreadconfig6 kreadconfig5; do
        command -v "$tool" >/dev/null 2>&1 || continue
        value=$("$tool" --file kdeglobals --group KScreen --key ScaleFactor 2>/dev/null) || value=
        if [ -n "$value" ]; then
            printf '%s\n' "$value"
            return 0
        fi
    done
    return 1
}

# --- GNOME ---
gnome_gsettings_scale() {
    command -v gsettings >/dev/null 2>&1 || return 1
    value=$(LC_ALL=C gsettings get org.gnome.desktop.interface scaling-factor 2>/dev/null) || return 1
    value=${value##* }
    [ -n "$value" ] || return 1
    printf '%s\n' "$value"
}

gnome_mutter_scale() {
    command -v gdbus >/dev/null 2>&1 || return 1
    state=$(LC_ALL=C run_limited gdbus call --session \
        --dest org.gnome.Mutter.DisplayConfig \
        --object-path /org/gnome/Mutter/DisplayConfig \
        --method org.gnome.Mutter.DisplayConfig.GetCurrentState 2>/dev/null) || return 1
    [ -n "$state" ] || return 1
    printf '%s\n' "$state" | tr '\n' ' ' |
        LC_ALL=C grep -oE '\([-0-9]+, *[-0-9]+, *[0-9]+(\.[0-9]+)?, *uint32 [0-9]+, *(true|false),' |
        LC_ALL=C awk '
            {
                scale = $3; gsub(/,/, "", scale)
                primary = $6; gsub(/,/, "", primary)
                if (first == "") first = scale
                if (primary == "true" && prim == "") prim = scale
                if (scale + 0 > max + 0) max = scale + 0
            }
            END {
                if (prim != "") print prim
                else if (first != "") print first
                else if (max > 0) print max
            }
        '
}

gnome_monitors_xml_scale() {
    config_home=${XDG_CONFIG_HOME:-${HOME:-}/.config}
    file="$config_home/monitors.xml"
    [ -r "$file" ] || return 1
    LC_ALL=C awk '
        /<configuration>/ { prim = ""; first = ""; inlm = 0 }
        /<logicalmonitor>/ { inlm = 1; lm_scale = ""; lm_primary = 0 }
        /<scale>/ {
            if (inlm) {
                line = $0
                sub(/.*<scale>/, "", line)
                sub(/<\/scale>.*/, "", line)
                lm_scale = line
            }
        }
        /<primary>yes<\/primary>/ { if (inlm) lm_primary = 1 }
        /<\/logicalmonitor>/ {
            if (inlm && lm_scale != "") {
                if (first == "") first = lm_scale
                if (lm_primary) prim = lm_scale
            }
            inlm = 0
        }
        /<\/configuration>/ {
            if (prim != "" || first != "") { lastprim = prim; lastfirst = first }
        }
        END {
            if (lastprim != "") print lastprim
            else if (lastfirst != "") print lastfirst
        }
    ' "$file"
}

# --- Generic X11/XSETTINGS ---
xft_dpi_scale() {
    dpi=
    if command -v xrdb >/dev/null 2>&1; then
        dpi=$(LC_ALL=C xrdb -query 2>/dev/null | LC_ALL=C awk '$1 == "Xft.dpi:" { print $2; exit }') || dpi=
    fi
    if [ -z "$dpi" ] && command -v xprop >/dev/null 2>&1; then
        dpi=$(LC_ALL=C xprop -root RESOURCE_MANAGER 2>/dev/null |
            LC_ALL=C grep -oE 'Xft\.dpi:[^0-9]*[0-9]+(\.[0-9]+)?' |
            LC_ALL=C head -n 1 | LC_ALL=C sed -E 's/^[^0-9]*//') || dpi=
    fi
    [ -n "$dpi" ] || return 1
    LC_ALL=C awk -v d="$dpi" 'BEGIN {
        d = d + 0
        if (d < 60 || d > 768) exit 1
        printf "%.6g\n", d / 96
    }'
}

try_candidate() {
    raw=$($1 2>/dev/null) || raw=
    [ -n "$raw" ] || return 0
    normalized=$(normalize "$raw") || { debug "ignoring invalid scale '$raw' from $1"; return 0; }
    if [ "$normalized" = 1 ]; then
        debug "$1 reported scale 1; leaving Qt at its default"
        exit 0
    fi
    debug "using scale $normalized from $1"
    printf '%s\n' "$normalized"
    exit 0
}

desktop=$(printf '%s %s %s' "${XDG_CURRENT_DESKTOP:-}" "${XDG_SESSION_DESKTOP:-}" "${DESKTOP_SESSION:-}" | tr '[:upper:]' '[:lower:]')
is_kde=0
is_gnome=0
case "$desktop" in *kde*|*plasma*) is_kde=1 ;; esac
case "$desktop" in *gnome*|*ubuntu*) is_gnome=1 ;; esac

# The X11/XWayland scale is authoritative for an xcb client.  On GNOME 51
# fractional scaling this is the XWayland integer scale (e.g. 2 for 1.25),
# which Xft.dpi reports.  Fall back to desktop-specific logical scales only
# when the X server does not expose Xft.dpi.
try_candidate xft_dpi_scale

if [ "$is_kde" = 1 ]; then
    if [ -n "${WAYLAND_DISPLAY:-}" ] || [ "${XDG_SESSION_TYPE:-}" = wayland ]; then
        try_candidate kde_xwayland_scale
        try_candidate kde_kscreen_scale
    else
        try_candidate kde_kscreen_scale
        try_candidate kde_kdeglobals_scale
    fi
fi

if [ "$is_gnome" = 1 ]; then
    try_candidate gnome_gsettings_scale
    try_candidate gnome_mutter_scale
    try_candidate gnome_monitors_xml_scale
fi

debug 'no desktop scale detected; leaving Qt at its default'
exit 0
