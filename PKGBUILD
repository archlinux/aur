# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=vulpi-bin
pkgver=0.16.10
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
sha256sums_x86_64=('0de463b0c8751cd14da536df56ba01992866629d4d7d2138100e57335cbce114')
source_aarch64=("vulpi-cli-v${pkgver}-linux-arm64.tar.gz::https://github.com/vulpi-apps/vulpi/releases/download/v${pkgver}/vulpi-cli-v${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('3bd396d2953e64b057bfb3167f98fced25c26b526ca9ff745a3bc8da48aa43e7')

package() {
  install -Dm755 "${srcdir}/vulpi" "${pkgdir}/usr/bin/vulpi"
  install -Dm644 "${srcdir}/licenses/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
