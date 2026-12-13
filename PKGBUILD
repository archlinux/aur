# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=revmux-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Supervised, auditable multi-agent code review"
arch=('x86_64' 'aarch64')
url="https://github.com/umputun/revmux"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/revmux_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/revmux_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('d15515dba4aa6e616ade2664589bdde678c5bf62af4c53a79e8702516e5510ad')
sha256sums_aarch64=('a59373460f96b5269a2b51ee823fcc21685fbf9c371c40de6cdf68fb0f3cf76d')

package() {
  install -Dm755 "revmux" "${pkgdir}/usr/bin/revmux"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
