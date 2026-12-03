# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reylo-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Import .sql files into TypeScript with full type inference and zero codegen"
arch=('x86_64' 'aarch64')
url="https://github.com/reylosql/reylo"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/reylo-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/reylo-linux-arm64.tar.gz")
sha256sums_x86_64=('6753ef2155fb2bed00334ad928ecabd2563a85d058ead1da8ca5701b2ce8324e')
sha256sums_aarch64=('ca2fbbcd4e12fcce9a18ba594d0bb6159d0d1b55dec02fa90673321fc35a5034')

package() {
  install -Dm755 "reylo" "${pkgdir}/usr/bin/reylo"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
