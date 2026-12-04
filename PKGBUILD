# Maintainer: pparaxan <xxdr@duck.com>
pkgname="dawn-bin"
pkgver=20261202.174758
_revision=2ec3ed59233cc649f6efafeda966d2215ed59e2c
pkgrel=1
pkgdesc="Google's open-source and native cross-platform implementation of WebGPU."
arch=("x86_64")
url="https://dawn.googlesource.com/dawn"
license=("Apache-2.0")
provides=("dawn" "tint")
conflicts=("tint")
options=("staticlibs")
source=("Dawn-${_revision}-ubuntu-latest-Release.tar.gz::https://github.com/google/dawn/releases/download/v${pkgver}/Dawn-${_revision}-ubuntu-latest-Release.tar.gz")
sha256sums=('09339c86ca908f374bd83772d77d641af5f603f47b8419fc308f24ca2dfd7597')

package() {
  local pkgsrc="${srcdir}/Dawn-${_revision}-ubuntu-latest-Release"

  install -d "${pkgdir}/usr/include" "${pkgdir}/usr/lib" "${pkgdir}/usr/bin"
  cp -a "${pkgsrc}/include/." "${pkgdir}/usr/include/"
  cp -a "${pkgsrc}/lib64/." "${pkgdir}/usr/lib/"
  install -m755 "${pkgsrc}/bin/tint" "${pkgsrc}/bin/tint_info" "${pkgdir}/usr/bin/"
}
