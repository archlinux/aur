# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.24
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (herdr-core / hc, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core' 'herdr-core')
conflicts=('regina-core' 'herdr-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.24/${_asset}")
sha256sums=('796f9344f7e0664b711f4c7ada56fbc7a62689850aeaf4f9336305e07fb40f9a')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
