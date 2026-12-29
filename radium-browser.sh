#!/bin/bash
# Starts Radium with the flags from these files, one per line
flags=()
for file in /etc/radium-browser-flags.conf "${XDG_CONFIG_HOME:-$HOME/.config}/radium-browser-flags.conf"; do
    [ -r "$file" ] || continue
    while read -r flag || [ -n "$flag" ]; do
        [[ -z $flag || $flag == \#* ]] || flags+=("$flag")
    done < "$file"
done

exec /opt/radium-browser/radium-browser-wrapper "${flags[@]}" "$@"
