# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.56
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (regina-core / rgn, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core')
conflicts=('regina-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.56/${_asset}")
sha256sums=('9f50ccde31c01e1a5571b2e6f7317cb2e8ef7f4dde6409ca273180225ce7e3f6')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
