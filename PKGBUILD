# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=leankg-bin
pkgver=0.42.0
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
sha256sums_x86_64=('7689447a9afa937ea6ff997e048aaedbb767e140e74c52186677c0b7d4054900')
sha256sums_aarch64=('f5e140ecd3cb0909c642e195632aa16a33b0d9616c25bfc31a4000433d247b70')

package() {
  install -Dm755 "leankg" "${pkgdir}/usr/bin/leankg"
  install -Dm755 "leankg-embed" "${pkgdir}/usr/bin/leankg-embed"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
