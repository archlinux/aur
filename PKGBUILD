# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.25
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (herdr-core / hc, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core' 'herdr-core')
conflicts=('regina-core' 'herdr-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.25/${_asset}")
sha256sums=('87df02e77fbcfb68f180132ca18fd19188324087fb90bb5d1891ba5e58b32c4c')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
