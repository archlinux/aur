# Maintainer: Ry2X <45420571+ry2x@users.noreply.github.com>

_pkgname=github-mobile-maxxing
pkgname="${_pkgname}-bin"
pkgver=1.4.0
pkgrel=1
pkgdesc="Material 3 Expressive GitHub client built with Compose Multiplatform"
arch=('x86_64')
url="https://github.com/neutron42-jp/github-mobile-maxxing"
license=('MIT')
depends=(
    'alsa-lib'
    'fontconfig'
    'glibc'
    'hicolor-icon-theme'
    'libglvnd'
    'libstdc++'
    'libx11'
    'libxext'
    'libxi'
    'libxrender'
    'libxtst'
)
optdepends=(
    'libsecret: store GitHub OAuth tokens in the Freedesktop Secret Service'
    'libnotify: desktop notifications via notify-send'
    'xdg-utils: open external links in the default browser'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
noextract=("${_pkgname}-${pkgver}-x86_64.AppImage")
source=(
    "${_pkgname}-${pkgver}-x86_64.AppImage::${url}/releases/download/v${pkgver}/${_pkgname}-x86_64.AppImage"
    "LICENSE-${pkgver}::https://raw.githubusercontent.com/neutron42-jp/${_pkgname}/v${pkgver}/LICENSE"
)
sha256sums=(
    'ce62a41855a666d470875e5500ea4eefb991f4609f6789aa3873d6eb9df01ce4'
    '89db1d1e0c1f7ce7d262a6e449baf3a6845d29b110a562633d4e4a991a931c98'
)

prepare() {
    chmod +x "${srcdir}/${_pkgname}-${pkgver}-x86_64.AppImage"
    rm -rf "${srcdir}/squashfs-root"
    "${srcdir}/${_pkgname}-${pkgver}-x86_64.AppImage" --appimage-extract >/dev/null
}

package() {
    install -dm755 "${pkgdir}/opt/${_pkgname}" "${pkgdir}/usr/bin"
    cp -a "${srcdir}/squashfs-root/usr/." "${pkgdir}/opt/${_pkgname}/"
    chmod -R u=rwX,go=rX "${pkgdir}/opt/${_pkgname}"

    ln -s "/opt/${_pkgname}/bin/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

    install -Dm644 "${srcdir}/squashfs-root/${_pkgname}.desktop" \
        "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
    install -Dm644 "${srcdir}/squashfs-root/${_pkgname}.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${_pkgname}.png"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
