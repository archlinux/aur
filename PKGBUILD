# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=woxi-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Wolfram Language interpreter written in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/ad-si/woxi"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/woxi-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/woxi-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('8e07db6874986484a406c15fc87a2669f071fab235f1b0089abf4a97e82ec144')
sha256sums_aarch64=('d9a19d0045847dcd00f71ee12d6dffb2769589b97f3ba54d1f43c033d02a2df9')

package() {
  install -Dm755 "woxi" "${pkgdir}/usr/bin/woxi"
  install -Dm644 "license.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "readme.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
