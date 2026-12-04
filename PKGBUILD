# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=participle-bin
pkgver=2.1.4
pkgrel=1
pkgdesc="Parser library for Go, with its participle code generation tool"
arch=('x86_64' 'aarch64')
url="https://github.com/alecthomas/participle"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/participle-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/participle-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('72940eb21c91ef5b6cc119e021a89e3bc44fbf3e41b0057e7c48153c6230844f')
sha256sums_aarch64=('f82e05bb5a2d8192bb6fbe34dc7c9d260d117d46e6054b0bac47c72c22669af2')

package() {
  install -Dm755 "participle" "${pkgdir}/usr/bin/participle"
  install -Dm644 "COPYING" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
