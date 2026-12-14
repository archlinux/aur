# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=3code-bin
pkgver=0.9.0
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
sha256sums_x86_64=('baf3d70d1970ead925afd4a9f090a55aadfff65fe389479c99c901cecb171f04')
sha256sums_aarch64=('5f3dc3d2fca6494a20b54a2bfa62e2ed51438c88405be3e346bcea2e424ae896')

package() {
  install -Dm755 "3code" "${pkgdir}/usr/bin/3code"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
