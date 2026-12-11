# Maintainer: pparaxan <xxdr@duck.com>
pkgname="dawn-bin"
pkgver=20261209.214942
_revision=a7b7e01214203c12146cd6e136360edc20ef8bda
pkgrel=1
pkgdesc="Google's open-source and native cross-platform implementation of WebGPU."
arch=("x86_64")
url="https://dawn.googlesource.com/dawn"
license=("Apache-2.0")
provides=("dawn" "tint")
conflicts=("tint")
options=("staticlibs")
source=("Dawn-${_revision}-ubuntu-latest-Release.tar.gz::https://github.com/google/dawn/releases/download/v${pkgver}/Dawn-${_revision}-ubuntu-latest-Release.tar.gz")
sha256sums=('7e8f115a3b5071d3f16f56009270889631bc32d94f13678eee859cf5359e71af')

package() {
  local pkgsrc="${srcdir}/Dawn-${_revision}-ubuntu-latest-Release"

  install -d "${pkgdir}/usr/include" "${pkgdir}/usr/lib" "${pkgdir}/usr/bin"
  cp -a "${pkgsrc}/include/." "${pkgdir}/usr/include/"
  cp -a "${pkgsrc}/lib64/." "${pkgdir}/usr/lib/"
  install -m755 "${pkgsrc}/bin/tint" "${pkgsrc}/bin/tint_info" "${pkgdir}/usr/bin/"
}
