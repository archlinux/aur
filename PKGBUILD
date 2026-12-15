# Maintainer: exceptionptr <schlosser.st@proton.me>
# Written by .github/workflows/aur.yml from packaging/aur/PKGBUILD.in
# in https://github.com/exceptionptr/exilix; change it there.
pkgname=exilix-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Exile UI for Path of Exile 2 on Linux: campaign guide, zone layouts, item info and poe.ninja prices"
arch=('x86_64')
url="https://exceptionptr.github.io/exilix/"
license=('Apache-2.0')
depends=('gtk3' 'webkit2gtk-4.1' 'gtk-layer-shell' 'libayatana-appindicator')
provides=('exilix')
conflicts=('exilix')
options=('!strip' '!debug')
# The Arch package from the GitHub release: its binary knows it was
# installed by pacman, so the app points to the package manager for updates.
source=("exilix-release-${pkgver}.pkg.tar.zst::https://github.com/exceptionptr/exilix/releases/download/v${pkgver}/exilix-bin-${pkgver}-1-x86_64.pkg.tar.zst")
noextract=("exilix-release-${pkgver}.pkg.tar.zst")
sha256sums=('259a93025bf81cd848077f039d00088cf6ce74b60cb8c439b04b2f44fb000808')

package() {
  bsdtar -xf "exilix-release-${pkgver}.pkg.tar.zst" -C "$pkgdir" --exclude '.*'
}
