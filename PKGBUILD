# Maintainer: pparaxan <xxdr@duck.com>
pkgname="dawn-bin"
pkgver=20261201.210833
_revision=55d0e94a63fa660f155e43702e4671d2e625346d
pkgrel=1
pkgdesc="Google's open-source and native cross-platform implementation of WebGPU."
arch=("x86_64")
url="https://dawn.googlesource.com/dawn"
license=("Apache-2.0")
provides=("dawn" "tint")
conflicts=("tint")
options=("staticlibs")
source=("Dawn-${_revision}-ubuntu-latest-Release.tar.gz::https://github.com/google/dawn/releases/download/v${pkgver}/Dawn-${_revision}-ubuntu-latest-Release.tar.gz")
sha256sums=('9cd2faa062de115b73229b708979f8d0334c682898f9d13779f72f5c0b3a99c0')

package() {
  local pkgsrc="${srcdir}/Dawn-${_revision}-ubuntu-latest-Release"

  install -d "${pkgdir}/usr/include" "${pkgdir}/usr/lib" "${pkgdir}/usr/bin"
  cp -a "${pkgsrc}/include/." "${pkgdir}/usr/include/"
  cp -a "${pkgsrc}/lib64/." "${pkgdir}/usr/lib/"
  install -m755 "${pkgsrc}/bin/tint" "${pkgsrc}/bin/tint_info" "${pkgdir}/usr/bin/"
}
