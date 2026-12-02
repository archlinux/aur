# Maintainer: Mahmoud Al Nagar <mnwhisperer@gmail.com>

pkgname=nectarlink-bin
pkgver=0.1.6
pkgrel=1
pkgdesc="A cross-platform client for Nectar"
arch=('x86_64')
url="https://github.com/thtbee/nectarlink"
license=('MIT')
depends=('gtk3' 'nss' 'alsa-lib')
provides=('nectarlink')
conflicts=('nectarlink')

source=("nectarlink_${pkgver}_amd64.deb::https://github.com/thtbee/nectarlink/releases/download/v${pkgver}/nectarlink_${pkgver}_amd64.deb")
sha256sums=('f734f3460d8fe70c494ea1e5095c148ca53e15b565bca0014b4a254c7a2fa760')

package() {
    tar xf "${srcdir}"/data.tar.* -C "${pkgdir}"
}
