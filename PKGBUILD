# Maintainer: Theodore Huang <teddyhuangnan@gmail.com>

_basename=freetoken-desktop
pkgname=${_basename}-bin
pkgver=0.2.0_beta.28
_pkgver=${pkgver/_/-}
pkgrel=1
pkgdesc="FreeToken brings datacenter-scale model serving to your desktop. Run massive models locally, fast and efficiently."
arch=("x86_64")
url="https://github.com/FlashML-org/FreeToken"
license=("Apache-2.0")
depends=("webkit2gtk-4.1" "gtk3" "libayatana-appindicator")
optdepends=("freetoken: the 'ft' engine CLI this panel drives (pip/uv install)")
provides=("$_basename")
conflicts=("$_basename")
options=("!debug")
makedepends=("libarchive")

source=("${_basename}-${pkgver}.pkg.tar.zst::${url}-Web/releases/download/v${_pkgver}/freetoken-desktop-x86_64.pkg.tar.zst")

sha256sums=('71337951159c62374a61cac72cc1853d2ef427ba8b2b5f24a1ab3342680e665f')

package() {
  bsdtar -xf ${_basename}-${pkgver}.pkg.tar.zst -C "$pkgdir"
  rm $pkgdir/.{PKGINFO,BUILDINFO,MTREE}
}
