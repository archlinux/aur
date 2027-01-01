# Maintainer: veeran

pkgname=exclusive-desktop-bin
pkgver=0.1.1
pkgrel=3
pkgdesc="Desktop client for Sivabharani Exclusive, a community of gadget owners"
arch=('x86_64')
url="https://sivabharani.in"
license=('LicenseRef-Proprietary')

depends=(
    'alsa-lib'
    'at-spi2-core'
    'cairo'
    'dbus'
    'expat'
    'glib2'
    'glibc'
    'gtk3'
    'hicolor-icon-theme'
    'libcups'
    'libdrm'
    'libgcc'
    'libnotify'
    'libx11'
    'libxcb'
    'libxcomposite'
    'libxdamage'
    'libxext'
    'libxfixes'
    'libxkbcommon'
    'libxrandr'
    'mesa'
    'nspr'
    'nss'
    'pango'
    'systemd-libs'
    'xdg-utils'
)

optdepends=(
    'noto-fonts: Additional font support'
    'noto-fonts-emoji: Emoji support'
)

provides=("exclusive-desktop=${pkgver}")
conflicts=('exclusive-desktop')
options=('!strip' '!debug')

source=("https://cdn.sivabharani.in/desktop/Exclusive-${pkgver}-linux-amd64.deb")
sha256sums=('0ae397ae46e0eb5a6d5384bb87c50e7e4cbb24e98753fc78b858a950c8aa25f5')

package() {
    bsdtar -xf data.tar.xz -C "$pkgdir"

    chmod 755 "$pkgdir/opt/Exclusive/chrome-sandbox"

    install -Dm644 \
        "$pkgdir/usr/share/doc/exclusive-desktop/copyright" \
        "$pkgdir/usr/share/licenses/$pkgname/copyright"
}
