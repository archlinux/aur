# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=vulpi-bin
pkgver=0.16.1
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
sha256sums_x86_64=('640b0772e704c3a67b8a22dad321b3e6e0e867b5c9aa0697da0557700f51b219')
source_aarch64=("vulpi-cli-v${pkgver}-linux-arm64.tar.gz::https://github.com/vulpi-apps/vulpi/releases/download/v${pkgver}/vulpi-cli-v${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('c96ff92846715001ee9dc50c231a72550f126430f931c5c0f0c5d21fa6f52378')

package() {
  install -Dm755 "${srcdir}/vulpi" "${pkgdir}/usr/bin/vulpi"
  install -Dm644 "${srcdir}/licenses/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
