# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=xbox-cli-bin
_pkgname=xbox-cli
pkgver=0.7.1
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
sha256sums_x86_64=('bcf570d33020ad6aca4846fbe35b2967171869f999f18457aba48d6857b7d10d')

package() {
  install -Dm755 xbox -t "${pkgdir}/usr/bin"
  install -Dm644 NOTICE.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
