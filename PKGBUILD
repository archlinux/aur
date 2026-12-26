# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pathviz-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="Small packet path visualizer for Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/iximiuz/pathviz"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pathviz_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pathviz_linux_arm64.tar.gz")
sha256sums_x86_64=('3859a729b07e269c75c2c62cb1254b94a81d81ddf2615f8addc1a6914120accf')
sha256sums_aarch64=('14598d10926047475ec198dc3b1165410efdd21f0fbe2376c1eaf318d14f4311')

package() {
  install -Dm755 "pathviz" "${pkgdir}/usr/bin/pathviz"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
