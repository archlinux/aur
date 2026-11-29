# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.22
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (herdr-core / hc, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core' 'herdr-core')
conflicts=('regina-core' 'herdr-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.22/${_asset}")
sha256sums=('2024dc5b5f7a4b3f90fbb48e621a64466c24d63b8be08a3ad30768ab0904b332')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
