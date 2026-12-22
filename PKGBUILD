# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=leankg-bin
pkgver=0.43.0
pkgrel=1
pkgdesc="Lean code knowledge graph for AI agents that saves tokens"
arch=('x86_64' 'aarch64')
url="https://github.com/FreePeak/LeanKG"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/FreePeak/LeanKG/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tgz::${_dl}/leankg-linux-amd64.tgz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tgz::${_dl}/leankg-linux-arm64.tgz")
sha256sums=('431e055b00bd929b2f5ea93082396d76fce779a2bb1173b8fc738dc82683463d')
sha256sums_x86_64=('4f08c87facf02f8e01ff3ae80ca663234a28348b13f3501ef816837f66c766b5')
sha256sums_aarch64=('e1905046ee0efb154a315fbb8ff5c968d771cb6325d7cb8d06a1c9b04a86c78e')

package() {
  install -Dm755 "leankg" "${pkgdir}/usr/bin/leankg"
  install -Dm755 "leankg-embed" "${pkgdir}/usr/bin/leankg-embed"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
