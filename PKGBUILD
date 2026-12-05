# Maintainer: patcito
pkgname=regina-core-bin
pkgver=0.1.40
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (regina-core / rgn, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
provides=('regina-core')
conflicts=('regina-core')

_asset="regina-core-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.40/${_asset}")
sha256sums=('82682b80ef0a14d2d5c425005b32a5fcf279f6aaf281eb2f5e815397f27401dc')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
