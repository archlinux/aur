# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cclens-bin
pkgver=0.5.1
pkgrel=1
pkgdesc="Inspect your Claude Code usage"
arch=('x86_64' 'aarch64')
url="https://github.com/lambdalisue/cclens"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/lambdalisue/cclens/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cclens-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cclens-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('b33f1865cc7966843924cc0dfec6acf95f52da6a1a4d355d6a6b26f43b924511')
sha256sums_x86_64=('724bc972a71cb736cf1c0aaf9d0f60a215566e70273b72ab833b96710e8aa9dd')
sha256sums_aarch64=('08e7b00a5fbd7626a257fee086cdf59c7774fa031aa06b499f6e062036404914')

package() {
  install -Dm755 "cclens" "${pkgdir}/usr/bin/cclens"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
