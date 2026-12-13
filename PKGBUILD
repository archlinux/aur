# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=vulpi-bin
pkgver=0.16.2
pkgrel=1
pkgdesc="Cross-platform desktop application framework CLI written in V (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://vulpi-apps.github.io/"
license=('MIT')
depends=('glibc')
optdepends=(
  'webkit2gtk-4.1: WebKitGTK 4.1 runtime for building and running Vulpi desktop apps'
  'gtk3: GTK 3 windowing toolkit for Vulpi desktop apps'
)
provides=('vulpi')
conflicts=('vulpi')
source_x86_64=("vulpi-cli-v${pkgver}-linux-x86_64.tar.gz::https://github.com/vulpi-apps/vulpi/releases/download/v${pkgver}/vulpi-cli-v${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('683780f6a44719b60715d983fc705437c7b46dd8b91cb684439f9368a2b3666e')
source_aarch64=("vulpi-cli-v${pkgver}-linux-arm64.tar.gz::https://github.com/vulpi-apps/vulpi/releases/download/v${pkgver}/vulpi-cli-v${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('53c32e949584bdc5d1c979794b5f06098ce915c8eb25d773b3ba5c19447422b2')

package() {
  install -Dm755 "${srcdir}/vulpi" "${pkgdir}/usr/bin/vulpi"
  install -Dm644 "${srcdir}/licenses/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
