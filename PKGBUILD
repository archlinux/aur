pkgname=multica-desktop-bin
pkgver=0.14.1
pkgrel=1
pkgdesc="The open-source managed agents platform. Turn coding agents into real teammates — assign tasks, track progress, compound skills - Desktop GUI"
arch=(x86_64 aarch64)
url="https://github.com/multica-ai/multica"
license=(MIT)

depends=("fuse2")
options=(!strip !debug)
conflicts=("multica-desktop")
provides=(multica-desktop)

_appimage_x86_64="multica-desktop-${pkgver}-linux-x86_64.AppImage"
source_x86_64=("${_appimage_x86_64}::https://github.com/multica-ai/multica/releases/download/v0.14.1/multica-desktop-0.14.1-linux-x86_64.AppImage")
sha256sums_x86_64=('ad27f22289ca88e271b8f0bbc4e0497b9d67237a2d91b7654a39f8ea03d3094b')
_appimage_aarch64="multica-desktop-${pkgver}-linux-arm64.AppImage"
source_aarch64=("${_appimage_aarch64}::https://github.com/multica-ai/multica/releases/download/v0.14.1/multica-desktop-0.14.1-linux-arm64.AppImage")
sha256sums_aarch64=('eff51ecdeeed5b9cd63fb44945321ff5e95f364e11527aac50076006ca85f1ac')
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