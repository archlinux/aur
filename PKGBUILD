# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mirrorproxy-bin
pkgver=1.8.3
pkgrel=1
pkgdesc="Mirror and download accelerator for GitHub, Docker, npm, PyPI, Cargo and more"
arch=('x86_64' 'aarch64')
url="https://github.com/inbjo/MirrorProxy"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/inbjo/MirrorProxy/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mirrorproxy-client-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mirrorproxy-client-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('d12faa744c2f445332aa3c981453269c10157d920bc433abfc9945f55b1454d8')
sha256sums_x86_64=('ae80b1e8bbd3444020ea7ce74dd26ee2eb5be099bf891a29df8022bdbd4701f1')
sha256sums_aarch64=('32a0a8587815be32e6393058728a876ffad67676b2984699766993ebf5dce916')

package() {
  install -Dm755 "mirrorproxy" "${pkgdir}/usr/bin/mirrorproxy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
