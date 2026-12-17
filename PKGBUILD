# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reylo-bin
pkgver=0.12.0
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
sha256sums_x86_64=('8fce32c11af4936359ff0ed599e4f498a7d75d765b625ad5609a77c19e324110')
sha256sums_aarch64=('251013cf7cda8486d36d496e4e788b824048e06ee7d0a032d3827cec9910531d')

package() {
  install -Dm755 "reylo" "${pkgdir}/usr/bin/reylo"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
