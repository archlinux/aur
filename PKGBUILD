# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kekkai-bin
pkgver=0.2.15
pkgrel=1
pkgdesc="Detect file tampering using content hashes stored in S3"
arch=('x86_64' 'aarch64')
url="https://github.com/catatsuy/kekkai"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kekkai-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kekkai-linux-arm64.tar.gz")
sha256sums_x86_64=('30ffb44fea3bfc5a1b8601ea3b88ff00310beb7ecc3c5557893f24d7df20313b')
sha256sums_aarch64=('8b8c8187d29b4b28718114c21deaecdfefee2d96deb6ea259db5264dd0ced363')

package() {
  install -Dm755 "kekkai" "${pkgdir}/usr/bin/kekkai"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
