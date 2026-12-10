# Maintainer: Carlos Aznarán <caznaranl@uni.pe>
pkgname=libnpy
pkgver=1.1.0
pkgrel=2
pkgdesc="C++ library for reading and writing of numpy's .npy files"
url="https://github.com/llohse/${pkgname}"
arch=(any)
license=(MIT)
depends=()
checkdepends=(meson cmake catch2-v2 python-numpy)
source=(${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz)
sha512sums=('e5560fbba4ea0c6daf8573d8b4f1b6bac93f621c664e46d36f3261d56e18f54a28747a2e5a1cb984b415d3fa7c24454fff353ffc97ff125e6a6c2dd914adbe20')

check() {
  cd ${pkgname}-${pkgver}
  arch-meson . builddir -Dtests=true
  meson compile -C builddir
  meson test -C builddir --print-errorlogs
}

package() {
  # install headers
  install -d ${pkgdir}/usr/include/${pkgname}
  install ${pkgname}-${pkgver}/include/npy.hpp ${pkgdir}/usr/include/${pkgname}
  install -Dm 644 ${pkgname}-${pkgver}/LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
