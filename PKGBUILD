# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cc-relay-bin
pkgver=0.0.22
pkgrel=1
pkgdesc="Fast LLM API gateway"
arch=('x86_64' 'aarch64')
url="https://github.com/omarluq/cc-relay"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/omarluq/cc-relay/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cc-relay_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cc-relay_${pkgver}_linux_arm64.tar.gz")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('23b130c3b4ea4bd2e3c87336ffcd08af8859df7044e869cbd5c658ef317b82e8')
sha256sums_aarch64=('182f71b3996ac512c8d8830c15ce2e6bed2489b722e8bc134c34f0ae5f46b154')

package() {
  install -Dm755 "cc-relay" "${pkgdir}/usr/bin/cc-relay"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
