# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hive-tui-bin
pkgver=0.77.0
pkgrel=1
pkgdesc="TUI for managing multiple AI agent sessions in isolated git environments"
arch=('x86_64' 'aarch64')
url="https://github.com/colonyops/hive"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'hive-bin')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/hive_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/hive_Linux_arm64.tar.gz")
sha256sums_x86_64=('05256659ad7ae7fa8437e20662c36730d3bd3eb21bd8e54c785370de81a42380')
sha256sums_aarch64=('054afb73967829c7680aa190d2710f7ecf744f51a2ac7140646126481fee2e14')

package() {
  install -Dm755 "hive" "${pkgdir}/usr/bin/hive"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
