# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=vulpi-bin
pkgver=0.25.0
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
sha256sums_x86_64=('829afe325699fa24f797ef45d850fbf4860e73dc0542f873b7fec766ed0ad9e5')
source_aarch64=("vulpi-cli-v${pkgver}-linux-arm64.tar.gz::https://github.com/vulpi-apps/vulpi/releases/download/v${pkgver}/vulpi-cli-v${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('cdf62ab01ce99e20121c50f1476aa21a749fcd3cc434f26ec7f2271d23c17dd4')

package() {
  install -Dm755 "${srcdir}/vulpi" "${pkgdir}/usr/bin/vulpi"
  install -Dm644 "${srcdir}/licenses/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
