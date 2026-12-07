# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mfp-bin
_pkgname=mfp
pkgver=0.3.2
pkgrel=1
pkgdesc="Play the music mixes from musicforprogramming.net in the terminal"
arch=('x86_64')
url="https://github.com/guptarohit/mfp"
license=('BSD-3-Clause')
depends=('alsa-lib' 'glibc' 'libgcc' 'openssl-3')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/guptarohit/mfp/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/mfp-${pkgver}-linux-x86_64-gnu")
sha256sums=('bcf8be19aad0e5e4136c869b7dcb29d700367b3f9314eda49dd244fee33ef280')
sha256sums_x86_64=('0dfd38e1131dc52cbe79c5e49f296aaf1e6898a0f1aa4bf4fdc854f46013a42d')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/mfp"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
