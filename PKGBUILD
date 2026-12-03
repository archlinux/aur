# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=xbox-cli-bin
_pkgname=xbox-cli
pkgver=0.6.1
pkgrel=1
pkgdesc="Official Xbox CLI to build, release and operate Xbox games from the terminal"
arch=('x86_64')
url="https://github.com/xbox/cli"
license=('MIT')
depends=('glibc' 'icu' 'libgcc' 'libstdc++' 'openssl')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source_x86_64=("${_pkgname}-${pkgver}-x86_64.zip::${url}/releases/download/v${pkgver}/xbox-linux-x64.zip")
sha256sums_x86_64=('060564ba608c7b59edbe8ea443232d11e1cec060ac0d3b6e88f421db7b500d14')

package() {
  install -Dm755 xbox -t "${pkgdir}/usr/bin"
  install -Dm644 NOTICE.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
