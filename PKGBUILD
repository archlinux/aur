# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=warden-bin
pkgver=0.23.0
pkgrel=1
pkgdesc="Secure gateway connecting AI agents to enterprise systems"
arch=('x86_64' 'aarch64')
url="https://github.com/stephnangue/warden"
license=('MPL-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/warden_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/warden_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('2f1779d2504fd19ff3352dadc375f9a396e7c40b945ae79b340565a853af7cf7')
sha256sums_aarch64=('0dbd9dbfc12f652be7b02de3ba1596a2585718f026089ec9572a2d2207176607')

package() {
  install -Dm755 "warden" "${pkgdir}/usr/bin/warden"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
