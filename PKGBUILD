# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.26
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (herdr-core / hc, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core' 'herdr-core')
conflicts=('regina-core' 'herdr-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.26/${_asset}")
sha256sums=('8967d2f3e3ce6b38d9c94799030dcc95f036f5c6630e8be5ae6be7d681788a8c')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
