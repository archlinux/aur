# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=revmux-bin
pkgver=0.4.1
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
sha256sums_x86_64=('8a5565604e1516e21f4f0e76c2001b2a2ffad6d129110f366ba0ea7d107b1d19')
sha256sums_aarch64=('943549672ee42f3f9986de08c8f2c92d0a8bf2eab1159df20e46b522fd4707b0')

package() {
  install -Dm755 "revmux" "${pkgdir}/usr/bin/revmux"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
