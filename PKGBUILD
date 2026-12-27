# Maintainer: HAHWUL <hahwul@gmail.com>
pkgname=gori
pkgver=0.12.0
pkgrel=1
pkgdesc="TUI web proxy (MITM) for inspecting, intercepting and replaying HTTP traffic."
arch=('x86_64')
url="https://github.com/hahwul/gori"
license=('Apache-2.0')
# The release binary is a static musl build, so it has no runtime depends.
source=(
  "gori-${pkgver}::https://github.com/hahwul/gori/releases/download/v${pkgver}/gori-v${pkgver}-linux-x86_64"
  "LICENSE-gori-${pkgver}::https://raw.githubusercontent.com/hahwul/gori/refs/tags/v${pkgver}/LICENSE"
)
sha256sums=(
  '7fa1f4dbc7a140f1f9d4ec5117456baabf47ff99d3c40b42a30a52703c0c3554'
  'c08cc1193b0e4b93e80ad4369dad510de8de3a071f7b931dfd321f157fb8e029'
)

package() {
  install -Dm755 "${srcdir}/gori-${pkgver}" "${pkgdir}/usr/bin/gori"
  install -Dm644 "${srcdir}/LICENSE-gori-${pkgver}" "${pkgdir}/usr/share/licenses/gori/LICENSE"
}
