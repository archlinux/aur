# Maintainer: agony <27015 at riseup dot net>

pkgname=keep-sorted-bin
pkgver=0.11.1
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
sha256sums_x86_64=('9ce147d9383368930a55a0cd69c0c16ddc09aac5d4f71800988da172aba7f4f1')
sha256sums_aarch64=('bfde11968a7558eec27d1a979313d5129f10ebb45622a58a563078aabbfd11bf')

package() {
  install -Dm755 "keep-sorted-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/keep-sorted"
}
