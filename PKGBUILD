# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=miao-bin
_pkgname=miao
pkgver=0.5.38
pkgrel=1
pkgdesc="Terminal AI coding agent that works with your own model providers"
arch=('x86_64' 'aarch64')
url="https://github.com/mttydev/miao"
license=('MIT')
depends=('glibc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/miao-linux-x64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/miao-linux-arm64.tar.gz")
sha256sums_x86_64=('16d9c3aac2801ba1754059c2aceea0917295cc40db7ed432c8e1bb155f9f4f4f')
sha256sums_aarch64=('711ea431041d2f8b253145ce3592e934d8f447a3298f075d4e58e9cafe5b3ff9')

package() {
  install -Dm755 miao miao-remote -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
