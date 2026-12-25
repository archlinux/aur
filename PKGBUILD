# Maintainer: Nikos Toutountzoglou <nikos.toutou@protonmail.com>

pkgname=tsduck-bin
_pkgver=3.46-5001
pkgver="${_pkgver%-*}"
pkgrel=2
pkgdesc="MPEG Transport Stream Toolkit"
arch=('x86_64' 'aarch64')
url="https://tsduck.io/"
license=('BSD-2-Clause')
depends=(
  'bash'
  'curl'
  'libgcc'
  'libstdc++'
  'glibc'
  'java-runtime'
  'libedit'
  'librist'
  'libusb'
  'openssl'
  'pcsclite'
  'python'
  'srt'
)
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
options=(!debug !strip)
source_x86_64=(
  "https://github.com/tsduck/tsduck/releases/download/v${_pkgver}/tsduck-${_pkgver}.fc44.x86_64.rpm"
  "https://github.com/tsduck/tsduck/releases/download/v${_pkgver}/tsduck-devel-${_pkgver}.fc44.x86_64.rpm"
)
source_aarch64=(
  "https://github.com/tsduck/tsduck/releases/download/v${_pkgver}/tsduck-${_pkgver}.fc44.aarch64.rpm"
  "https://github.com/tsduck/tsduck/releases/download/v${_pkgver}/tsduck-devel-${_pkgver}.fc44.aarch64.rpm"
)
sha256sums_x86_64=('cc7e1fc26f4727b3f4a499f3e66e1ada27622b735ec30be9c7646218fd303da7'
                   'c5ecac1356915bd5c5bcc8995c5d6ad04770b973cea3d5ac8a376681f5da7b9e')
sha256sums_aarch64=('4ca84725c93806401957c5a6def6396e91cdc0dc0b102947be44a7b4b5f7d161'
                    '171b722d53c5047dc2af350aac353b75cde28b3651d2c52b6219b1a7fc28c7f5')

prepare() {
  # Move all libs to /usr/lib
  mv "${srcdir}/usr/lib64" "${srcdir}/usr/lib"
  cp -r "${srcdir}/lib/udev" "${srcdir}/usr/lib"
}

package() {
  install -dm755 "${pkgdir}/usr"
  install -dm755 "${pkgdir}/etc"
  cp -r --no-preserve=ownership "${srcdir}"/{etc,usr} "${pkgdir}"
  install -Dm644 "${srcdir}/usr/share/doc/tsduck/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et:
