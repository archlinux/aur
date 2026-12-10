pkgname=pane-bin
pkgver=2.4.281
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
source_x86_64=("${_appimage_x86_64}::https://github.com/greenfield-inc/Pane/releases/download/v2.4.281/Pane-2.4.281-linux-x86_64.AppImage")
sha256sums_x86_64=('fba3d2acb7d52a1175f688f4911a76502c20a5f1ef00cc8988c7ac6c8c0dfdc6')
_appimage_aarch64="Pane-${pkgver}-linux-arm64.AppImage"
source_aarch64=("${_appimage_aarch64}::https://github.com/greenfield-inc/Pane/releases/download/v2.4.281/Pane-2.4.281-linux-arm64.AppImage")
sha256sums_aarch64=('57b6f76a3860e741306896ab602122e97688a9e52bd5c15c2cbbb78eb9892809')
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