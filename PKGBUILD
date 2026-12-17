# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=loopers-oss-bin
pkgver=2.25.3
pkgrel=1
pkgdesc="Firewall for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/try-loopers/loopers-oss"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/loopers_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/loopers_Linux_arm64.tar.gz")
sha256sums_x86_64=('33a6b93e25c57b975681c9fed4ce83f9888a882aa4e128771a12a5f80462818b')
sha256sums_aarch64=('ed693c2805371f28f204cdd3e8b376a19ea83fd46d0a501832088c2d3816fffc')

package() {
  install -Dm755 "loopers" "${pkgdir}/usr/bin/loopers"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
