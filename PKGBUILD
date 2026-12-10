# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reylo-bin
pkgver=0.11.1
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
sha256sums_x86_64=('2e653e35cd399323400e26fda0179d739af4495fabd3e3f79edb7516f4481249')
sha256sums_aarch64=('f4727e70d7db72a7b030b37409c091921fde032723c9f4b4c85815d15b169e7c')

package() {
  install -Dm755 "reylo" "${pkgdir}/usr/bin/reylo"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
