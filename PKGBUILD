# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wardgate-bin
pkgver=0.20.0
pkgrel=1
pkgdesc="Security gateway for AI agents with credential isolation and policy-gated execution"
arch=('x86_64' 'aarch64')
url="https://github.com/wardgate/wardgate"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wardgate_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wardgate_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('3a2c38b2848818c2c5005d62e35550f79934b324d873cbea9d8d0fc633cdaf26')
sha256sums_aarch64=('d2abdd9aa859190c81b711072f7ca37b0b8af72277db12d0a741f62bf47bcdd5')

package() {
  install -Dm755 "wardgate" "${pkgdir}/usr/bin/wardgate"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
