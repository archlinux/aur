# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=net-merge-bin
pkgver=0.4.5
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
sha256sums_x86_64=('d54ce3f7634e64860fab558ecf75344eab7f4c052f99be5197f8b0dc95fb50f1')
sha256sums_aarch64=('b612f5c2c4b242d4ee75952bf42fcba4c49f95126e3ba5037ccf6b3c358582d6')

package() {
  install -Dm755 "net-merge" "${pkgdir}/usr/bin/net-merge"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
