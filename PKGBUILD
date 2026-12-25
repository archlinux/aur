# Maintainer: Nikos Toutountzoglou <nikos.toutou@protonmail.com>

pkgname=dektec-avfifo-examples
# Versioning scheme (per Arch package guidelines):
#   pkgver = the upstream version of AvFifoExamples, which DekTec publishes as
#            a release date only ("June 2025" on https://www.dektec.com/downloads/SDK/)
#   pkgrel = rebuilds of the same examples source against a newer LinuxSDK
#            (_sdkver); reset to 1 whenever pkgver changes
# The previous pkgver (2025.12) was a historical mix-up with LinuxSDK
# 2025.12.0; upstream never released a "December 2025" examples tarball
# (the tarball is unchanged since 2025-06-04). The epoch corrects the
# versioning scheme, which requires a downgrade in pure pkgver terms.
epoch=1
pkgver=2025.06
pkgrel=3
_sdkver=2026.12.0
pkgdesc='Code examples demonstrating the AvFifo API for receiving and transmitting SMPTE 2110 streams'
arch=('x86_64')
url="https://www.dektec.com/downloads/SDK/#linux"
license=('LicenseRef-custom')
depends=(
  'dektec-drivers-dkms'
  'libgcc'
  'libstdc++'
  'glibc' 
  'sdl2'
)
makedepends=('make')
source=("https://www.dektec.com/products/SDK/DTAPI/Downloads/LinuxSDK_v${_sdkver}.tar.gz"
        "https://www.dektec.com/products/SDK/AvFifoExamples/downloads/avfifoexamples.tar.gz")
sha256sums=('1902287a0c4214801b0256c0ccbea3ac349b63eb00842c21369418c32e4a6681'
            'd697bd5a17999d6f5aacef3cea607669ca6e1350a2238aee451c4415e2f60171')

prepare() {
  # Define common paths
  local dtapi_include="LinuxSDK/DTAPI/Include"
  local dtapi_lib="LinuxSDK/DTAPI/Lib/GCC7.5.0"
  local avfifo_examples="avfifo_examples"
  local dtapi_dest_include="${avfifo_examples}/Common/DTAPI/include"
  local dtapi_dest_lib="${avfifo_examples}/Common/DTAPI/lib"

  # Include DTAPI (SDK) for AvFifo
  cp "${dtapi_include}/DTAPI.h" "${dtapi_dest_include}"
  cp "${dtapi_include}/DTAPI_AvFifo.h" "${dtapi_dest_include}"
  cp -r "${dtapi_lib}"/* "${dtapi_dest_lib}"
}

build() {
  # Compile AvFifoRx
  cd "${srcdir}/avfifo_examples/AvFifo_VideoRx"
  make

  # Compile AvFifoTx
  cd "${srcdir}/avfifo_examples/AvFifo_VideoTx"
  make
}

package() {
  # Install AvFifoRx and AvFifoTx binaries
  install -Dm755 "${srcdir}/avfifo_examples/AvFifo_VideoRx/AvFifo_VideoRx" "${pkgdir}/usr/bin/AvFifo_VideoRx"
  install -Dm755 "${srcdir}/avfifo_examples/AvFifo_VideoTx/AvFifo_VideoTx" "${pkgdir}/usr/bin/AvFifo_VideoTx"
  
  # Install license file
  install -Dm644 "${srcdir}/LinuxSDK/License" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # Install documentation
  install -Dm644 "${srcdir}/avfifo_examples/README" "${pkgdir}/usr/share/doc/${pkgname}/README"
  install -Dm644 "${srcdir}/avfifo_examples/DTAPI Reference - AvFifo.pdf" \
    "${pkgdir}/usr/share/doc/${pkgname}/DTAPI_Reference_AvFifo.pdf"
}

# vim:set ts=2 sw=2 et:
