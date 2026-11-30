# Maintainer: Martin Wimpress <code@wimpress.io>

pkgname=ia-get-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='File downloader for archive.org'
arch=('x86_64' 'aarch64')
url='https://ia-get.wimpys.world'
license=('MIT')
provides=('ia-get')
conflicts=('ia-get')
options=('!strip')
source=(
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/wimpysworld/ia-get/refs/tags/v0.3.0/LICENSE"
  "README-${pkgver}.md::https://raw.githubusercontent.com/wimpysworld/ia-get/refs/tags/v0.3.0/README.md"
)
sha256sums=(
  'cfc40ed36b62073a33d47baceceb7e9a1d8a646620c4deaeee1e432402bfe142'
  'fe0d828265eb5621c39114b75952592fff9491d5e3a900eab81c1edf9e4ef64d'
)
source_x86_64=("ia-get-${pkgver}-x86_64::https://github.com/wimpysworld/ia-get/releases/download/v0.3.0/ia-get-linux-amd64")
sha256sums_x86_64=('ead82dc0aed921af87b2cdc9d1c63b158bc4db3e76fd593b34ef4470c5a1b6e7')
source_aarch64=("ia-get-${pkgver}-aarch64::https://github.com/wimpysworld/ia-get/releases/download/v0.3.0/ia-get-linux-arm64")
sha256sums_aarch64=('5972cab47f3ec5ae1b016484aa41da2b2fffbc34db58051026efd7e7e51cf073')

package() {
  install -Dm755 "${srcdir}/ia-get-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ia-get"
  install -Dm644 "${srcdir}/README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
