# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.70
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (regina-core / rgn, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core')
conflicts=('regina-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.70/${_asset}")
sha256sums=('f292ac6c91ab1de2173b716c4e4e2658144eb4ce2ac728236db36071be92393b')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
