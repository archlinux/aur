pkgname=irori-bin
pkgver=1.6.0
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
source_x86_64=("${_appimage_x86_64}::https://github.com/irori-app/irori/releases/download/v1.6.0/Irori-1.6.0-x86_64.AppImage")
sha256sums_x86_64=('198108afcc067793be8cb4858ba389499391cb6cb8b334511224e4ef30348c3d')
_appimage_aarch64="Irori-${pkgver}-aarch64.AppImage"
source_aarch64=("${_appimage_aarch64}::https://github.com/irori-app/irori/releases/download/v1.6.0/Irori-1.6.0-aarch64.AppImage")
sha256sums_aarch64=('319392f16f90b971da57aac8315b3948a34a69fb4faa44857c8324701111da25')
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