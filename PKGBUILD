# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=miao-bin
_pkgname=miao
pkgver=0.5.34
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
sha256sums_x86_64=('7dd946e8852f975cc59f49b8b3160931e6f72f793947a565551bb3374001e1d8')
sha256sums_aarch64=('d890e9b6579b1d03dca0d330e47b9d1c0c7094223003bbf0021cb87cce405e3e')

package() {
  install -Dm755 miao miao-remote -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
