# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sablier-bin
pkgver=1.22.2
pkgrel=1
pkgdesc="Start your containers on demand, shut them down automatically when there's no activity"
arch=('x86_64' 'aarch64')
url="https://github.com/sablierapp/sablier"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sablier-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sablier-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('23909ffcd5f98de48c3b9a68d852e4f609f494c4048e71c72e4d819ef0d30dfd')
sha256sums_aarch64=('898882df3f373f004f3989b86ad57701055148190138df7a79aae9efa33fe5a9')

package() {
  install -Dm755 "sablier" "${pkgdir}/usr/bin/sablier"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
