# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=3code-bin
pkgver=0.9.1
pkgrel=1
pkgdesc="Economical coding agent"
arch=('x86_64' 'aarch64')
url="https://github.com/capocasa/3code"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/3code-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/3code-linux-arm64.tar.gz")
sha256sums_x86_64=('1c2115c4076efb922de7a94b0fc4558817ad59171682f524e1f2af8a5d1edeb0')
sha256sums_aarch64=('181615415aa6972303c1b2fd9f347110465793415261ab1b184e97cc6e8d39c6')

package() {
  install -Dm755 "3code" "${pkgdir}/usr/bin/3code"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
