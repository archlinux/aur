# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=llm-ls-bin
_pkgname=llm-ls
pkgver=0.5.3
pkgrel=1
pkgdesc="Language server that uses LLMs for code completion"
arch=('x86_64' 'aarch64')
url="https://github.com/huggingface/llm-ls"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/huggingface/llm-ls/${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.gz::${_dl}/llm-ls-x86_64-unknown-linux-gnu.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.gz::${_dl}/llm-ls-aarch64-unknown-linux-gnu.gz")
sha256sums=('82bd177cdfe6d443d2c6ec4f431833152913d48868a5753e628ff8349a2a8146')
sha256sums_x86_64=('aff26ba9c5cf7ddc39b2fc8109fb3a13619347cebc60adbe8f3474a0ccebb44b')
sha256sums_aarch64=('c6544318988f6d69134e76073dc4eadeb624fa4dfaf7d1c1fdc3cfd82f73cda2')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/llm-ls"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
