# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=vulpi
pkgver=0.16.10
pkgrel=1
pkgdesc="Cross-platform desktop application framework CLI written in V (source build)"
arch=('x86_64' 'aarch64')
url="https://vulpi-apps.github.io/"
license=('MIT')
depends=('glibc')
makedepends=('vlang')
optdepends=(
  'webkit2gtk-4.1: WebKitGTK 4.1 runtime for building and running Vulpi desktop apps'
  'gtk3: GTK 3 windowing toolkit for Vulpi desktop apps'
)
provides=('vulpi')
conflicts=('vulpi-bin')
source=("vulpi-${pkgver}.tar.gz::https://github.com/vulpi-apps/vulpi/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('4f63ca90b559d0501530571ead6f53292f8200441571104ed74613c3dfb9d9ed')

build() {
  cd "${srcdir}/vulpi-${pkgver}" || return 1
  mkdir -p "${srcdir}/.vmodules"
  ln -sfn "${srcdir}/vulpi-${pkgver}" "${srcdir}/.vmodules/vulpi"
  VMODULES="${srcdir}/.vmodules" v -no-parallel -prod -cc gcc -o vulpi cmd/vulpi/
}

package() {
  cd "${srcdir}/vulpi-${pkgver}" || return 1
  install -Dm755 vulpi "${pkgdir}/usr/bin/vulpi"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
