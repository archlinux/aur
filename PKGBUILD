# Maintainer: Samiul Quoreshi Sourav <sourav at l3v11.eu.org>

pkgname=dalfox-bin
_pkgname=${pkgname%-bin}
pkgver=3.3.0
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
sha256sums_x86_64=('7b6deb400cda5a100b7a8978e46ef974133df61e9ad1df5ed014c37093037a1c')
sha256sums_aarch64=('2af849a6fbeb28326d6e52d0f3e3684e5afd0b789302d84717aa64fe50d752e5')

package() {
  install -Dm755 "$srcdir/${_pkgname}-v$pkgver-linux-$CARCH"/${_pkgname} "$pkgdir/usr/bin/${_pkgname}"
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE.txt"
}
