# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=1667-bin
pkgver=0.11.6
pkgrel=1
pkgdesc="Full-screen terminal environment for writing fiction with language models"
arch=('x86_64' 'aarch64')
url="https://github.com/1667-ai/1667"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tgz::${_dl}/1667-ai-linux-x64-${pkgver}.tgz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tgz::${_dl}/1667-ai-linux-arm64-${pkgver}.tgz")
sha256sums_x86_64=('d9a7c0d0808ae7ae959fec4c1abf33a2807b6de3b788b5137efbfd7f0f64f758')
sha256sums_aarch64=('1f31130dd0c77cd06f8c2bb86534d9f79114f999bcb75a529cd46d63b8bfb30e')

package() {
  install -Dm755 "package/bin/1667" "${pkgdir}/usr/bin/1667"
  install -Dm644 "package/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
