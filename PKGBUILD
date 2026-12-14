# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=toktrack-bin
pkgver=2.23.0
pkgrel=1
pkgdesc="Fast token and cost tracker for LLM coding tools"
arch=('x86_64' 'aarch64')
url="https://github.com/mag123c/toktrack"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mag123c/toktrack/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/toktrack-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/toktrack-linux-arm64.tar.gz")
sha256sums=('5315058f302bf7aa21a1d9aa77973721b8b3e31c817f20eddeefd115321705e3')
sha256sums_x86_64=('0eba482f732d4bf9fca1ae179f6a11e362f72bb9d397f13fdfa5ab2ebab51c65')
sha256sums_aarch64=('80d281daa63a4c25c1756437e7ef741639fbcb8f7c0cd5c7b6856e769f3b41b9')

package() {
  install -Dm755 "toktrack" "${pkgdir}/usr/bin/toktrack"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
