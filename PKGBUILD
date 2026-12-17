pkgname=irori-bin
pkgver=1.6.7
pkgrel=1
pkgdesc="Every game you own, around one fire - native game launcher"
arch=(x86_64 aarch64)
url="https://irori.app"
license=(GPL-3.0-or-later)

depends=("fuse2" "fontconfig" "freetype2" "gcc-libs" "glibc" "libxcb" "systemd-libs" "vulkan-icd-loader" "wayland")
optdepends=("webkit2gtk-4.1: store sign-in window (a Web API key or browser sign-in works without it)" "umu-launcher: run Windows games with umu" "wine: run Windows games with the system Wine" "gamemode: GameMode while playing" "mangohud: MangoHud overlay")
options=(!strip !debug)
conflicts=("irori")
provides=(irori)

_appimage_x86_64="Irori-${pkgver}-x86_64.AppImage"
source_x86_64=("${_appimage_x86_64}::https://github.com/irori-app/irori/releases/download/v1.6.7/Irori-1.6.7-x86_64.AppImage")
sha256sums_x86_64=('7b3d358506644833d6eb8a00bb79f738b74bb6380d5189d1356b870cbf9b9857')
_appimage_aarch64="Irori-${pkgver}-aarch64.AppImage"
source_aarch64=("${_appimage_aarch64}::https://github.com/irori-app/irori/releases/download/v1.6.7/Irori-1.6.7-aarch64.AppImage")
sha256sums_aarch64=('2c598143dba91e291f7b8cf76fcecb359b1254cacf95e40ba96226ed43d0ec10')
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
    ln -s "/opt/${pkgname}/${_appimage}" "${pkgdir}/usr/bin/irori"

    # Install extra files from srcdir (e.g., LICENSE alongside AppImage)

    cd "${srcdir}/squashfs-root"
    find . -maxdepth 1 -name '*.desktop' -exec \
        install -Dm644 {} "${pkgdir}/usr/share/applications/irori.desktop" \;

    # Only the first Exec=/Icon= belong to the launcher entry; desktop actions further
    # down keep their own commands (e.g. `Exec=app --big-picture`).
    sed -i '0,/^Exec=/s|^Exec=.*|Exec=irori %U|' \
        "${pkgdir}/usr/share/applications/irori.desktop"
    sed -i '0,/^Icon=/s|^Icon=.*|Icon=irori|' \
        "${pkgdir}/usr/share/applications/irori.desktop"
    if [ -d usr/share/icons ]; then
        cp -r usr/share/icons "${pkgdir}/usr/share/"
        find "${pkgdir}/usr/share/icons" -type d -exec chmod 755 {} +
        find "${pkgdir}/usr/share/icons" -type f -exec chmod 644 {} +
        find "${pkgdir}/usr/share/icons" -name '*.png' -o -name '*.svg' | while read -r icon; do
            dir=$(dirname "$icon")
            base=$(basename "$icon")
            ext="${base##*.}"
            name="${base%.*}"
            [ "$name" = "irori" ] && continue
            mv "$icon" "${dir}/irori.${ext}"
        done
    fi
    # Install root-level icons to pixmaps (first matching png or svg)
    for f in *.png *.svg; do
        [ -f "$f" ] || continue
        ext="${f##*.}"
        install -Dm644 "$f" "${pkgdir}/usr/share/pixmaps/irori.${ext}"
        break
    done
}