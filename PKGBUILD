# Maintainer: Samiul Quoreshi Sourav <sourav at l3v11.eu.org>

pkgname=gowitness-bin
_pkgname=${pkgname%-bin}
pkgver=3.2.2
pkgrel=1
pkgdesc="Web screenshot utility using Chrome Headless (binary release)"
arch=('x86_64' 'armv7h' 'aarch64')
url="https://github.com/sensepost/gowitness"
license=('GPL-3.0-only')
depends=('chromium')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip')
source=("LICENSE::https://github.com/sensepost/gowitness/raw/${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-linux-amd64")
source_armv7h=("${_pkgname}-${pkgver}-armv7h::${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-linux-arm")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-linux-arm64")
sha256sums=('8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903')
sha256sums_x86_64=('063ac21063ec96992a9bd7216bf05b3e96afa01a05e1a908490a2b42f573a12a')
sha256sums_armv7h=('e5fd9215db333a56ce6a9999e22e31036c4eb489358053f5bb0f7a203c6f7ec3')
sha256sums_aarch64=('207f4abd2e6129f601346e44a3768e0549dd39a4498ee8602b1774b1a100c477')

package() {
  install -Dm755 "$srcdir/${_pkgname}-$pkgver-$CARCH" "$pkgdir/usr/bin/gowitness"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
