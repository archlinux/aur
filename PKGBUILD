# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sablier-bin
pkgver=1.22.0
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
sha256sums_x86_64=('20e0549598d4476738d9045c9238625bc88d0c3e670e96d41f82875f1d0bd276')
sha256sums_aarch64=('4ad50f43355b191e23daece7ecf1ced0a1a9a288245c7d2b633c6050815735e4')

package() {
  install -Dm755 "sablier" "${pkgdir}/usr/bin/sablier"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
