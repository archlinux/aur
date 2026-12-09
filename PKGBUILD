# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reylo-bin
pkgver=0.11.0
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
sha256sums_x86_64=('7977dd5b3379294b1f614f9907ede0225b95c3ab0dfc40034e8480923ffa49de')
sha256sums_aarch64=('7c2b57f9cd91c412bce491802f2be4616f4035cef1577018eb4b88bf0d33e8e9')

package() {
  install -Dm755 "reylo" "${pkgdir}/usr/bin/reylo"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
