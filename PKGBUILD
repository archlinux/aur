pkgname=multica-desktop-bin
pkgver=0.13.0
pkgrel=3
pkgdesc="The open-source managed agents platform. Turn coding agents into real teammates — assign tasks, track progress, compound skills - Desktop GUI"
arch=(x86_64 aarch64)
url="https://github.com/multica-ai/multica"
license=(MIT)

depends=("fuse2")
options=(!strip !debug)
conflicts=("multica-desktop")
provides=(multica-desktop)

_appimage_x86_64="multica-desktop-${pkgver}-linux-x86_64.AppImage"
source_x86_64=("${_appimage_x86_64}::https://github.com/multica-ai/multica/releases/download/v0.13.0/multica-desktop-0.13.0-linux-x86_64.AppImage")
sha256sums_x86_64=('9cedbffeabe0d7e8dfc6bf40d0388992f5e33021c5de8e35491a9163dc736961')
_appimage_aarch64="multica-desktop-${pkgver}-linux-arm64.AppImage"
source_aarch64=("${_appimage_aarch64}::https://github.com/multica-ai/multica/releases/download/v0.13.0/multica-desktop-0.13.0-linux-arm64.AppImage")
sha256sums_aarch64=('4971ff4ad28bd534694f2d5c83366f46b6cbba242c8f6a2f414486cc3fbdaf6f')
case "${CARCH}" in
    x86_64) _appimage="${_appimage_x86_64}" ;;
    aarch64) _appimage="${_appimage_aarch64}" ;;
esac
noextract=("${_appimage}")

prepare() {
    chmod +x "${_appimage}"
    ./"${_appimage}" --appimage-extract
}

package() {
    install -Dm755 "${srcdir}/${_appimage}" \
        "${pkgdir}/opt/${pkgname}/${_appimage}"

    install -dm755 "${pkgdir}/usr/bin"
    ln -s "/opt/${pkgname}/${_appimage}" "${pkgdir}/usr/bin/multica-desktop"

    # Install extra files from srcdir (e.g., LICENSE alongside AppImage)

    cd "${srcdir}/squashfs-root"
    find . -maxdepth 1 -name '*.desktop' -exec \
        install -Dm644 {} "${pkgdir}/usr/share/applications/multica-desktop.desktop" \;

    # Only the first Exec=/Icon= belong to the launcher entry; desktop actions further
    # down keep their own commands (e.g. `Exec=app --big-picture`).
    sed -i '0,/^Exec=/s|^Exec=.*|Exec=multica-desktop %U|' \
        "${pkgdir}/usr/share/applications/multica-desktop.desktop"
    sed -i '0,/^Icon=/s|^Icon=.*|Icon=multica-desktop|' \
        "${pkgdir}/usr/share/applications/multica-desktop.desktop"
    if [ -d usr/share/icons ]; then
        cp -r usr/share/icons "${pkgdir}/usr/share/"
        find "${pkgdir}/usr/share/icons" -type d -exec chmod 755 {} +
        find "${pkgdir}/usr/share/icons" -type f -exec chmod 644 {} +
        find "${pkgdir}/usr/share/icons" -name '*.png' -o -name '*.svg' | while read -r icon; do
            dir=$(dirname "$icon")
            base=$(basename "$icon")
            ext="${base##*.}"
            name="${base%.*}"
            [ "$name" = "multica-desktop" ] && continue
            mv "$icon" "${dir}/multica-desktop.${ext}"
        done
    fi
    # Install root-level icons to pixmaps (first matching png or svg)
    for f in *.png *.svg; do
        [ -f "$f" ] || continue
        ext="${f##*.}"
        install -Dm644 "$f" "${pkgdir}/usr/share/pixmaps/multica-desktop.${ext}"
        break
    done
}