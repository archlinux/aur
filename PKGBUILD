pkgname=superset-bin
pkgver=2.0.24
pkgrel=1
pkgdesc="Code Editor for the AI Agents Era - Run an army of Claude Code, Codex, etc. on your machine"
arch=(x86_64)
url="https://superset.sh"
license=(custom)

depends=("fuse2" "hicolor-icon-theme")
options=(!strip !debug)
conflicts=("superset-desktop-bin")
provides=(superset-desktop)

_appimage="superset-${pkgver}-${arch}.AppImage"
source=("${_appimage}::https://github.com/ParadevAI/Paradev/releases/download/desktop-v${pkgver}/paradev-${pkgver}-x86_64.AppImage")
sha256sums=('3f90587b8af54650a81192b2ad556ee446926f6446d0901285755dbed0492075')
noextract=("${_appimage}")

prepare() {
    chmod +x "${_appimage}"
    ./"${_appimage}" --appimage-extract
}

package() {
    install -Dm755 "${srcdir}/${_appimage}" \
        "${pkgdir}/opt/${pkgname}/${_appimage}"

    install -dm755 "${pkgdir}/usr/bin"
    ln -s "/opt/${pkgname}/${_appimage}" "${pkgdir}/usr/bin/superset-desktop"

    # Install extra files from srcdir (e.g., LICENSE alongside AppImage)

    cd "${srcdir}/squashfs-root"
    find . -maxdepth 1 -name '*.desktop' -exec \
        install -Dm644 {} "${pkgdir}/usr/share/applications/superset-desktop.desktop" \;

    # Only the first Exec=/Icon= belong to the launcher entry; desktop actions further
    # down keep their own commands (e.g. `Exec=app --big-picture`).
    sed -i '0,/^Exec=/s|^Exec=.*|Exec=superset-desktop %U|' \
        "${pkgdir}/usr/share/applications/superset-desktop.desktop"
    sed -i '0,/^Icon=/s|^Icon=.*|Icon=superset-desktop|' \
        "${pkgdir}/usr/share/applications/superset-desktop.desktop"
    if [ -d usr/share/icons ]; then
        cp -r usr/share/icons "${pkgdir}/usr/share/"
        find "${pkgdir}/usr/share/icons" -type d -exec chmod 755 {} +
        find "${pkgdir}/usr/share/icons" -type f -exec chmod 644 {} +
        find "${pkgdir}/usr/share/icons" -name '*.png' -o -name '*.svg' | while read -r icon; do
            dir=$(dirname "$icon")
            base=$(basename "$icon")
            ext="${base##*.}"
            name="${base%.*}"
            [ "$name" = "superset-desktop" ] && continue
            mv "$icon" "${dir}/superset-desktop.${ext}"
        done
    fi
    # Install root-level icons to pixmaps (first matching png or svg)
    for f in *.png *.svg; do
        [ -f "$f" ] || continue
        ext="${f##*.}"
        install -Dm644 "$f" "${pkgdir}/usr/share/pixmaps/superset-desktop.${ext}"
        break
    done
}