# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.36
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (herdr-core / rgn, hc kept as an alias, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core' 'herdr-core')
conflicts=('regina-core' 'herdr-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.36/${_asset}")
sha256sums=('f648f591ac9e97d79eeaa59fa80c72c0a4f2ec6f6c82eb211adbc88b5b661bef')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
