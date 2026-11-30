# Maintainer: <alejo.co@proton.me>
pkgname=light-json-lsp-bin
_pkgname=light-json-lsp
pkgver=0.1.0
pkgrel=1
pkgdesc='Lightweight JSON Language Server written in Rust (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/libkakashi/light-json-lsp'
license=('MIT')
depends=('glibc' 'gcc-libs' 'openssl')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')

source=(
  "${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/libkakashi/light-json-lsp/v${pkgver}/LICENSE"
)
source_x86_64=(
  "${_pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-x86_64-linux.tar.gz"
)
source_aarch64=(
  "${_pkgname}-${pkgver}-aarch64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-aarch64-linux.tar.gz"
)

sha256sums=('c09ec560c48fafd07eb5cf57402d693a427c6e785f714b429675df74d9595e3e')
sha256sums_x86_64=('a07498ccb5c8ab6aa9402dcb2c998811dd7d26c99ea26d00b4e5f72aab85c1dd')
sha256sums_aarch64=('b4ecbce6fcdeeec263e400f9cb4d95439931e681f70c51047a67f183f79a49d6')

package() {
  install -Dm755 "${srcdir}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "${srcdir}/${_pkgname}-${pkgver}-LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
