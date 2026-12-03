# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hive-tui-bin
pkgver=0.76.0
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
sha256sums_x86_64=('aad45687e8585c29e14274cd285edb40b7b4d1f0b5d6df62095d2ce7a779b6ff')
sha256sums_aarch64=('b8035e3f739a567a040d374bd4d3d48e6b7e9d7cb332cb279b09f796b1287456')

package() {
  install -Dm755 "hive" "${pkgdir}/usr/bin/hive"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
