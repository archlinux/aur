# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=vulpi-bin
pkgver=0.14.0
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
sha256sums_x86_64=('c790f553fbf1047fdbd512208922bfaf3a6394f3d4d82e62db2dae731b7d55b6')
source_aarch64=("vulpi-cli-v${pkgver}-linux-arm64.tar.gz::https://github.com/vulpi-apps/vulpi/releases/download/v${pkgver}/vulpi-cli-v${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('05d2868eb8038f909a76d2f3e721daeee64554202d20e2f2f1a8bcececc10d2b')

package() {
  install -Dm755 "${srcdir}/vulpi" "${pkgdir}/usr/bin/vulpi"
  install -Dm644 "${srcdir}/licenses/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
