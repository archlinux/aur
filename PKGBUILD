# Maintainer: Samiul Quoreshi Sourav <sourav at l3v11.eu.org>

pkgname=dalfox-bin
_pkgname=${pkgname%-bin}
pkgver=3.4.0
pkgrel=1
pkgdesc="Powerful open-source XSS scanner and utility focused on automation (binary release)"
arch=('x86_64' 'aarch64')
url="https://github.com/hahwul/dalfox"
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip')
source=("LICENSE.txt::https://github.com/hahwul/dalfox/raw/v${pkgver}/LICENSE.txt")
source_x86_64=("${_pkgname}-v${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${_pkgname}-v${pkgver}-aarch64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-linux-aarch64.tar.gz")
sha256sums=('ffb8b51dc4186526fa4cc8226e458f8655dcfa2feed8e90a8543d77441b8e572')
sha256sums_x86_64=('0339fbf1f5739a885511c964468583be9462bf1f8feca1033c8fc8f5851d37c8')
sha256sums_aarch64=('2bcf46672d802e406abd146fc78c0df1565e96401645336f7cca228f3c052315')

package() {
  install -Dm755 "$srcdir/${_pkgname}-v$pkgver-linux-$CARCH"/${_pkgname} "$pkgdir/usr/bin/${_pkgname}"
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE.txt"
}
