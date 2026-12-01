# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.31
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (herdr-core / rgn, hc kept as an alias, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core' 'herdr-core')
conflicts=('regina-core' 'herdr-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.31/${_asset}")
sha256sums=('e440578278e7fbef39036e9c61119d73d479924f4359190e36d4c1b6da39982b')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
