# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cretopass-bin
pkgver=1.1.2
pkgrel=1
pkgdesc="Terminal password manager that keeps a tree of secrets in one age-encrypted file"
arch=('x86_64' 'aarch64')
url="https://github.com/dmitrytuk/cretopass"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cretopass-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cretopass-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('8cdf477f761f800bbbd4d0f3e59bed037664fd34efe23137b2438958fd03646a')
sha256sums_aarch64=('3ca00ef91d56a8d48724422037e5042ee179d35baf9053f0ec4e7c6dbfbc5a6f')

package() {
  install -Dm755 "cretopass" "${pkgdir}/usr/bin/cretopass"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-THIRD-PARTY" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
