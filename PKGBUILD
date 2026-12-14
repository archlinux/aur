# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=fogping-bin
pkgver=1.6.2
pkgrel=1
pkgdesc="Lightweight SmokePing-like network latency monitor with a web UI"
arch=('x86_64')
url="https://github.com/githubflyideas/fogping"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/fogping-v${pkgver}-linux-amd64.tar.gz")
sha256sums_x86_64=('d32ae8a4ed75cf1ad2fef7a5126d299c333979c7ec9cd3fa6a02d50e23b90e55')

package() {
  install -Dm755 "fogping" "${pkgdir}/usr/bin/fogping"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
