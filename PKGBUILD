# Maintainer: Theodore Huang <teddyhuangnan@gmail.com>
#
# Generated from a template by an automated updater;
# changes made here are overwritten by the next update.

_basename=freetoken-desktop
pkgname=${_basename}-bin
pkgver=0.2.0_beta.29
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

# The desktop panel is versioned independently of the FreeToken engine:
# its releases live in FlashML-org/FreeToken-Web, tagged v0.2.0-beta.N.
source=("${_basename}-${pkgver}.pkg.tar.zst::https://github.com/FlashML-org/FreeToken-Web/releases/download/v${pkgver/_/-}/${_basename}-x86_64.pkg.tar.zst")

sha256sums=('ad3ef633a1a85fd7021f0f7383867b75e738763f1dd67cf049c57ba568cc3a85')

package() {
  bsdtar -xf ${_basename}-${pkgver}.pkg.tar.zst -C "$pkgdir"
  rm $pkgdir/.{PKGINFO,BUILDINFO,MTREE}
}
