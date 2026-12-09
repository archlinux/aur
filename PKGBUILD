# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=fault-bin
pkgver=1.1.1
pkgrel=1
pkgdesc="Language for building system dynamic models"
arch=('x86_64' 'aarch64')
url="https://github.com/Fault-lang/Fault"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/fault_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/fault_Linux_arm64.tar.gz")
sha256sums_x86_64=('01d787022b1fbdcfd948b105814b791079e9c42c6010432803922c392d1e2616')
sha256sums_aarch64=('60811f23eb6ed34d1bf4355eefbc4634c1eddf228332937c9bf24436658f0523')

package() {
  install -Dm755 "fault" "${pkgdir}/usr/bin/fault"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
