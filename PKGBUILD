# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.39
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (herdr-core / rgn, hc kept as an alias, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core' 'herdr-core')
conflicts=('regina-core' 'herdr-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.39/${_asset}")
sha256sums=('12a16e7ce0c65fd185ce9ce432891a88164a62029aaee53c7ff522cda8431658')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
