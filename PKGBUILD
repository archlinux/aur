# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.23
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (herdr-core / hc, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core' 'herdr-core')
conflicts=('regina-core' 'herdr-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.23/${_asset}")
sha256sums=('cc299263a7219c01ac61f98213b3310e8883f30961cd2a0d9e785eab5498682c')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
