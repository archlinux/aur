# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.64
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (regina-core / rgn, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core')
conflicts=('regina-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.64/${_asset}")
sha256sums=('c13b28438c8ff916004c0348ab4fd536f099f8700b6774b68a741e82f9579afe')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
