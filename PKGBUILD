# Maintainer: Umut Dag <me@umtdg.com>

pkgname=quark-quick-access-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Quick access application for Proton Pass using pass-cli'
arch=('x86_64')
url='https://github.com/umtdg/quark'
license=('MIT')

depends=(
    'cairo'
    'desktop-file-utils'
    'gdk-pixbuf2'
    'glib2'
    'gtk3'
    'hicolor-icon-theme'
    'libsoup3'
    'pango'
    'webkit2gtk-4.1'
)

options=('!strip' '!emptydirs')

source=("${url}/releases/download/v${pkgver}/Quark_${pkgver}_amd64.deb")
sha256sums=('5e2a65f6584a4bffcb1d1827679ff842a0ae643bcc7ac097534c4fff133f3b57')

package() {
    tar -xvf data.tar.gz -C "${pkgdir}"
}
