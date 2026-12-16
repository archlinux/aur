# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=contexere-bin
pkgver=0.9.5
pkgrel=1
pkgdesc="One place for the skills, keys and memory of every AI agent you use"
arch=('x86_64' 'aarch64')
url="https://github.com/fajarhide/contexere"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/fajarhide/contexere/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/contexere-v${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/contexere-v${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('ca91fcffe95e96a770086635fe5540d184714c21bf6d7d7fa03a598462915d5f')
sha256sums_aarch64=('1c2eb31d4edbb2fa035bd8ee9d305c41cb44ad78661ef2b6a4ddab33b25a010b')

package() {
  install -Dm755 "contexere" "${pkgdir}/usr/bin/contexere"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
