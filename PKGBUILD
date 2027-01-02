# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=net-merge-bin
pkgver=0.4.9
pkgrel=1
pkgdesc="Use all your internet connections at once on Windows, macOS, Linux and Android: per-connection load balancing over Wi-Fi, Ethernet, mobile data and phone tethers"
arch=('x86_64' 'aarch64')
url="https://github.com/net-merge/net-merge"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/net-merge-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/net-merge-linux-aarch64.tar.gz")
sha256sums_x86_64=('2c6602a353cd09c35c2ca603c345746e399521305bbf538e9929f7e637a7e77f')
sha256sums_aarch64=('63144c216589e470c1fe303c4828467e43ed66eb9f6b5e1d523caa08c4c73461')

package() {
  install -Dm755 "net-merge" "${pkgdir}/usr/bin/net-merge"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
