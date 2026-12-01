# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pkgname="docker-language-server"
pkgname="${_pkgname}-bin"
pkgver=0.20.2
pkgrel=1
pkgdesc="Language server for Dockerfiles, Compose files, and Bake files"
arch=(
  'aarch64'
  'x86_64'
)
url="https://github.com/docker/${_pkgname}"
license=(
  'Apache-2.0'
)
provides=(
  "${_pkgname}"
)
conflicts=(
  "${_pkgname}"
)
_pkgsrc="${pkgver}-${pkgver}"
source=(
  "${_pkgsrc}-README.md::${url}/raw/refs/tags/v${pkgver}/README.md"
  "${_pkgsrc}-LICENSE::${url}/raw/refs/tags/v${pkgver}/LICENSE"
)
source_aarch64=(
  "${_pkgsrc}-aarch64::${url}/releases/download/v${pkgver}/${_pkgname}-linux-arm64-v${pkgver}"
)
source_x86_64=(
  "${_pkgsrc}-x86_64::${url}/releases/download/v${pkgver}/${_pkgname}-linux-amd64-v${pkgver}"
)
sha256sums=('e2b41a9e7cf6624bf5eb01bad18ce2b845ab6e5155fee64e66da213a4dfa784c'
            '7c87873291f289713ac5df48b1f2010eb6963752bbd6b530416ab99fc37914a8')
sha256sums_aarch64=('8c269140a4e347f7e9308b694ec74a455c49d97800e37c02cdcdcbe409bc13ae')
sha256sums_x86_64=('62001a70c364b37c91ffc64483ef9da8a38abd23b7bcda1a91379006a018830d')

package() {
  cd "${srcdir}"
  install -vDm755 "${_pkgsrc}-${CARCH}"  "${pkgdir}/usr/bin/${_pkgname}"
  install -vDm644 "${_pkgsrc}-README.md" "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -vDm644 "${_pkgsrc}-LICENSE"   "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE.md"
}
