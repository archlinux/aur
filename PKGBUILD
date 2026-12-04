# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=onwatch-bin
pkgver=2.14.18
pkgrel=1
pkgdesc="Track AI API quotas across providers in real time"
arch=('x86_64' 'aarch64')
url="https://github.com/onllm-dev/onWatch"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/onllm-dev/onWatch/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/onwatch-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/onwatch-linux-arm64")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('f2e1809ba50d2f2dd3076722da12697cf5721cc9174ac38f23b707adfc2041a0')
sha256sums_aarch64=('889ceecc95fd87dc118a824da00da3aeabe1e15912f33b65dd002673dab3386b')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/onwatch"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
