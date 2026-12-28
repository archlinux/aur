# Maintainer: Maverick <owsmyf@gmail.com>
# Contributor: msojocs <jiyecafe@gmail.com>
# Contributor: ccat3z <c0ldcat3z@gmail.com>
# Contributor: bruceutut <zttt183525594@gmail.com>

pkgname=wechat-devtools
pkgver=2.02.2612020
pkgrel=2
epoch=2
pkgdesc="The development tools for wechat projects"
arch=(x86_64)
url="https://github.com/msojocs/wechat-web-devtools-linux"
license=("MIT")
depends=(
    "alsa-lib"
    "at-spi2-core"
    "gtk3"
    "libcups"
    "libxkbcommon"
    "mesa"
    "nss"
)
conflicts=(
    "wechat-devtools-appimage"
    "wechat-devtools-bin"
)
makedepends=("imagemagick")
options=(!strip)
_appimage="${pkgname}-${pkgver}.AppImage"
source_x86_64=(
    "${_appimage}::https://github.com/msojocs/wechat-web-devtools-linux/releases/download/v${pkgver}-1/WeChat_Dev_Tools_v${pkgver}-1_x86_64_linux.AppImage"
    'wechat-devtools.desktop'
)
noextract=("${_appimage}")
sha256sums_x86_64=('67d72215c405577069891f78897fb4ad6b75f72d75b20636c619dee4e0654e27'
                   'c1079fb390d01702e00e9789e9fd9a9d363be19d5ca8c45dc4c4538c8d8d368c')

prepare() {
    chmod +x "${_appimage}"
    ./"${_appimage}" --appimage-extract >/dev/null
}

package() {
    # Install the extracted AppImage contents
    install -dm755 "${pkgdir}/opt/${pkgname}"
    cp -a "${srcdir}/squashfs-root/bin" \
          "${srcdir}/squashfs-root/electron" \
          "${srcdir}/squashfs-root/resources" \
          "${pkgdir}/opt/${pkgname}/"
    chmod -R a+rX "${pkgdir}/opt/${pkgname}"

    # Command-line entry points (GUI and CLI)
    install -dm755 "${pkgdir}/usr/bin"
    ln -s "/opt/${pkgname}/bin/wechat-devtools" \
        "${pkgdir}/usr/bin/wechat-devtools"
    ln -s "/opt/${pkgname}/bin/wechat-devtools-cli" \
        "${pkgdir}/usr/bin/wechat-devtools-cli"

    install -Dm644 "${srcdir}/wechat-devtools.desktop" \
        "${pkgdir}/usr/share/applications/wechat-devtools.desktop"

    # Icons in multiple sizes plus pixmaps fallback, so every desktop
    # environment's menu can resolve the themed icon name
    install -Dm644 "${srcdir}/squashfs-root/wechat-devtools.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/wechat-devtools.png"
    install -Dm644 "${srcdir}/squashfs-root/wechat-devtools.png" \
        "${pkgdir}/usr/share/pixmaps/wechat-devtools.png"
    for _size in 256 128 64 48; do
        magick "${srcdir}/squashfs-root/wechat-devtools.png" \
            -resize "${_size}x${_size}" \
            "${srcdir}/wechat-devtools-${_size}.png"
        install -Dm644 "${srcdir}/wechat-devtools-${_size}.png" \
            "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/wechat-devtools.png"
    done
}
