#!/bin/sh
# makepkg download agent for the Dungeon Fray archive: fetch-archive.sh URL OUTPUT
#
# ModDB blocks scripted downloads and the game's license forbids mirroring it,
# so the archive has to be downloaded in a browser. This looks for it where the
# browser saves files (and in the home folder) and hands it to makepkg, which
# then checks its sha256 sum. If it isn't there, it explains what to do.

out=$2
name=dungeonfray0.8full-linux-only.tar.gz
start=https://www.moddb.com/downloads/start/111916

downloads=$(xdg-user-dir DOWNLOAD 2>/dev/null)
for dir in "$downloads" "$HOME/Downloads" "$HOME"; do
    [ -n "$dir" ] && [ -f "$dir/$name" ] || continue
    echo "  -> Using $dir/$name" >&2
    cp -- "$dir/$name" "$out" && exit 0
done

cat >&2 <<EOF

  Dungeon Fray has to be downloaded by hand: ModDB blocks downloads from scripts,
  and the game's license doesn't allow hosting a copy anywhere else.

    1. Open this link in your browser; the download starts by itself:
       $start
    2. Save $name to your Downloads folder.
    3. Run the same install command again (for example: paru -S dungeonfray-linux).

EOF
exit 1
