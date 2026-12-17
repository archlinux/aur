# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=net-merge-bin
pkgver=0.4.6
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
sha256sums_x86_64=('2632a5876fd37fed47aff95b6f2cafe6d5e9308936f7284a58447872d549fcb3')
sha256sums_aarch64=('733f9dc3d580247d5e6a6c037e8aa95c1cf7511c9e40c2b8400fdd000624c899')

package() {
  install -Dm755 "net-merge" "${pkgdir}/usr/bin/net-merge"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
