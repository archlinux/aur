# Maintainer: agony <27015 at riseup dot net>

pkgname=keep-sorted-bin
pkgver=0.12.0
pkgrel=1
pkgdesc='Language-agnostic formatter that sorts lines between two markers in a larger file (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/google/keep-sorted'
license=('Apache-2.0')
provides=("keep-sorted=${pkgver}")
conflicts=('keep-sorted')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("keep-sorted-${pkgver}-x86_64::${_release}/keep-sorted_linux_amd64")
source_aarch64=("keep-sorted-${pkgver}-aarch64::${_release}/keep-sorted_linux_arm64")
sha256sums_x86_64=('7ee6258121689254519ef7443aaefbd7dc940dd09762ddd2d0f8dbb957b7b9b0')
sha256sums_aarch64=('e4a9ca0a75d253dd2c3ff87e7904ae643892050eb385539aaff6ea0d99e4fdfe')

package() {
  install -Dm755 "keep-sorted-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/keep-sorted"
}
