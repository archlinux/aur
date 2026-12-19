# Maintainer: pparaxan <xxdr@duck.com>
pkgname="dawn-bin"
pkgver=20261217.201829
_revision=2d345a2a2961091563064168fd1151fbf078aef9
pkgrel=1
pkgdesc="Google's open-source and native cross-platform implementation of WebGPU."
arch=("x86_64")
url="https://dawn.googlesource.com/dawn"
license=("Apache-2.0")
provides=("dawn" "tint")
conflicts=("tint")
options=("staticlibs")
source=("Dawn-${_revision}-ubuntu-latest-Release.tar.gz::https://github.com/google/dawn/releases/download/v${pkgver}/Dawn-${_revision}-ubuntu-latest-Release.tar.gz")
sha256sums=('c3f75033fdb4c7d699a7acafd9e1410741094b9f3ae61a36479c0df146585fb6')

package() {
  local pkgsrc="${srcdir}/Dawn-${_revision}-ubuntu-latest-Release"

  install -d "${pkgdir}/usr/include" "${pkgdir}/usr/lib" "${pkgdir}/usr/bin"
  cp -a "${pkgsrc}/include/." "${pkgdir}/usr/include/"
  cp -a "${pkgsrc}/lib64/." "${pkgdir}/usr/lib/"
  install -m755 "${pkgsrc}/bin/tint" "${pkgsrc}/bin/tint_info" "${pkgdir}/usr/bin/"
}
