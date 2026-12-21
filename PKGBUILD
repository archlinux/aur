# Maintainer: Umut Dag <me@umtdg.com>

pkgname=quark-quick-access-bin
pkgver=0.3.1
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
sha256sums=('5711d92c5b12146713f9844484c33961b1bad37d65d50b8c7e2670fe803b901d')

package() {
    tar -xvf data.tar.gz -C "${pkgdir}"
}
