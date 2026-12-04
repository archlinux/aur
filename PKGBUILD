pkgname=pane-bin
pkgver=2.4.272
pkgrel=1
pkgdesc="Terminal-native AI agent manager — any provider, one unified interface"
arch=(x86_64 aarch64)
url="https://github.com/dcouple/Pane"
license=(AGPL-3.0)

depends=("fuse2")
options=(!strip !debug)
conflicts=("pane")
provides=(pane)

_appimage_x86_64="Pane-${pkgver}-linux-x86_64.AppImage"
source_x86_64=("${_appimage_x86_64}::https://github.com/greenfield-inc/Pane/releases/download/v2.4.272/Pane-2.4.272-linux-x86_64.AppImage")
sha256sums_x86_64=('aafe126e8b04cc3bc0daadd5f7fc1170ad3bc5a656e9d2ef33fd39d8de95d07f')
_appimage_aarch64="Pane-${pkgver}-linux-arm64.AppImage"
source_aarch64=("${_appimage_aarch64}::https://github.com/greenfield-inc/Pane/releases/download/v2.4.272/Pane-2.4.272-linux-arm64.AppImage")
sha256sums_aarch64=('255b1035ac11c9146e94dea77520af1c389a31e7241b0b887ac6bf1c7000ac43')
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
    ln -s "/opt/${pkgname}/${_appimage}" "${pkgdir}/usr/bin/pane"

    # Install extra files from srcdir (e.g., LICENSE alongside AppImage)

    cd "${srcdir}/squashfs-root"
    find . -maxdepth 1 -name '*.desktop' -exec \
        install -Dm644 {} "${pkgdir}/usr/share/applications/pane.desktop" \;

    # Only the first Exec=/Icon= belong to the launcher entry; desktop actions further
    # down keep their own commands (e.g. `Exec=app --big-picture`).
    sed -i '0,/^Exec=/s|^Exec=.*|Exec=pane %U|' \
        "${pkgdir}/usr/share/applications/pane.desktop"
    sed -i '0,/^Icon=/s|^Icon=.*|Icon=pane|' \
        "${pkgdir}/usr/share/applications/pane.desktop"
    if [ -d usr/share/icons ]; then
        cp -r usr/share/icons "${pkgdir}/usr/share/"
        find "${pkgdir}/usr/share/icons" -type d -exec chmod 755 {} +
        find "${pkgdir}/usr/share/icons" -type f -exec chmod 644 {} +
        find "${pkgdir}/usr/share/icons" -name '*.png' -o -name '*.svg' | while read -r icon; do
            dir=$(dirname "$icon")
            base=$(basename "$icon")
            ext="${base##*.}"
            name="${base%.*}"
            [ "$name" = "pane" ] && continue
            mv "$icon" "${dir}/pane.${ext}"
        done
    fi
    # Install root-level icons to pixmaps (first matching png or svg)
    for f in *.png *.svg; do
        [ -f "$f" ] || continue
        ext="${f##*.}"
        install -Dm644 "$f" "${pkgdir}/usr/share/pixmaps/pane.${ext}"
        break
    done
}