# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hongdown-bin
pkgver=0.5.4
pkgrel=1
pkgdesc="Markdown formatter enforcing Hong Minhee's style conventions"
arch=('x86_64' 'aarch64')
url="https://github.com/dahlia/hongdown"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.bz2::${_dl}/hongdown-${pkgver}-x86_64-unknown-linux-gnu.tar.bz2")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.bz2::${_dl}/hongdown-${pkgver}-aarch64-unknown-linux-gnu.tar.bz2")
sha256sums_x86_64=('b2ba2c593bc321469f4396db17d6b181700b9cd18c2fa9b4526da578e27d2a95')
sha256sums_aarch64=('939defd69bb2ece0460defce489737037d6df8a2fdcdafa89f2be71524d1e4ce')

package() {
  install -Dm755 "hongdown" "${pkgdir}/usr/bin/hongdown"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
