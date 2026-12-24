# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.75
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (regina-core / rgn, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core')
conflicts=('regina-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.75/${_asset}")
sha256sums=('b00da715d743595a0af752fafe1121a5ae35db3978aeb76610d45fef89e7d6f1')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
