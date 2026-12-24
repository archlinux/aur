# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=miao-bin
_pkgname=miao
pkgver=0.5.41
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
sha256sums_x86_64=('bcd7155c5e4df759bc96dd6947a0ab6246ffb96c3465aa28e0d6938b90698548')
sha256sums_aarch64=('b8111339b3ee229957cd5ab21e48978f52e8aaab69976d1eebd2d3a3e596ef94')

package() {
  install -Dm755 miao miao-remote -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
