# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=git-ai-bin
pkgver=1.7.8
pkgrel=1
pkgdesc="Git extension for tracking AI-generated code in your repositories"
arch=('x86_64' 'aarch64')
url="https://github.com/git-ai-project/git-ai"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/git-ai-project/git-ai/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/git-ai-linux-x64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/git-ai-linux-arm64")
sha256sums=('8b630f843b98bfd63133e8b196c85cee003af873c2f70219c662c09afcbbfa84')
sha256sums_x86_64=('db443fed985c5be6427ed2ab7d3dc2518a44aa0f29f95e3ff6f82fa7936061d8')
sha256sums_aarch64=('ecfacc19c77afb75a6228a5cf1e5da71b62510160ad6aa7af990162920d98dfa')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/git-ai"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
