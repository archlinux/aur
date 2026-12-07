# Maintainer: Carlos Prieto <prietus@live.com>

pkgname=livefetch-bin
_pkgname=livefetch
pkgver=0.2.0
pkgrel=1
pkgdesc="Fastfetch-style system info with animated logos (kitty, iTerm2, sixel)"
arch=('x86_64')
url="https://github.com/prietus/livefetch"
license=('MIT')
depends=('glibc' 'gcc-libs' 'libwebp')
optdepends=(
    'pciutils: GPU detection'
    'iproute2: local IP detection'
    'procps-ng: window manager and audio server detection'
    'glib2: GTK theme, icons and font (gsettings)'
    'xorg-xprop: window manager name on X11'
    'xorg-xrandr: display resolution on X11'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('70d4b9f249954be867fd401565e57db8ac610d4f5d66bc351d419cc94b1856f8')

package() {
    cd "${_pkgname}-v${pkgver}-linux-x86_64"
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 THIRD-PARTY-LICENSES "${pkgdir}/usr/share/licenses/${_pkgname}/THIRD-PARTY-LICENSES"
}
