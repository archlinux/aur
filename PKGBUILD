# Maintainer: fr0stb1rd <fr0stb1rd@proton.me>

pkgname=jubbio-bin
_pkgname=jubbio
pkgver=4.0.7
pkgrel=2
pkgdesc="Official desktop client for Jubbio (community chat & voice platform)"
arch=('x86_64')
url="https://jubbio.com"
license=('LicenseRef-proprietary')
depends=(
    'alsa-lib'
    'cairo'
    'dbus'
    'gcc-libs'
    'glib2'
    'glibc'
    'gtk3'
    'hicolor-icon-theme'
    'libsoup3'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
    'libxtst'
    'webkit2gtk-4.1'
)
provides=("${_pkgname}" "${_pkgname}-client")
conflicts=("${_pkgname}" "${_pkgname}-client")
options=('!strip' '!debug')

source_x86_64=("${pkgname}-${pkgver}.deb::https://cdn.jubbio.com/downloads/v${pkgver}/Jubbio.deb")
sha512sums_x86_64=('cc8d7c6e54cad6d334f1ab6240b47164b5e1ccff3ed538fa3e2596b5f21646cd59e0b7b65b6be02eb324c1a17a9012c88b870d190a293caecc17843522d82c9f')

package() {
    # makepkg unpacks the outer .deb; the payload compression may change between releases
    bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}"

    # Upstream ships /usr/bin/Jubbio (its desktop file uses Exec=Jubbio); add lowercase aliases
    chmod 755 "${pkgdir}/usr/bin/Jubbio"
    ln -s Jubbio "${pkgdir}/usr/bin/${_pkgname}"
    ln -s Jubbio "${pkgdir}/usr/bin/${_pkgname}-client"

    # Legacy pixmaps path
    install -Dm644 "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png" \
        "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"

    # Third-party notices
    install -Dm644 "${pkgdir}/usr/share/doc/${_pkgname}/THIRD_PARTY_NOTICES.md" \
        "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
}
