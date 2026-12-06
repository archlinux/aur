# Maintainer: pparaxan <xxdr@duck.com>
pkgname="dawn-bin"
pkgver=20261204.172925
_revision=46a766f6195ba35f28cf7aa1baa7e344cdfa1375
pkgrel=1
pkgdesc="Google's open-source and native cross-platform implementation of WebGPU."
arch=("x86_64")
url="https://dawn.googlesource.com/dawn"
license=("Apache-2.0")
provides=("dawn" "tint")
conflicts=("tint")
options=("staticlibs")
source=("Dawn-${_revision}-ubuntu-latest-Release.tar.gz::https://github.com/google/dawn/releases/download/v${pkgver}/Dawn-${_revision}-ubuntu-latest-Release.tar.gz")
sha256sums=('15da21ebd677d742c5187a17ec4ce46be0f87d5d8d15337d9ecf4c29e29ee1e1')

package() {
  local pkgsrc="${srcdir}/Dawn-${_revision}-ubuntu-latest-Release"

  install -d "${pkgdir}/usr/include" "${pkgdir}/usr/lib" "${pkgdir}/usr/bin"
  cp -a "${pkgsrc}/include/." "${pkgdir}/usr/include/"
  cp -a "${pkgsrc}/lib64/." "${pkgdir}/usr/lib/"
  install -m755 "${pkgsrc}/bin/tint" "${pkgsrc}/bin/tint_info" "${pkgdir}/usr/bin/"
}
