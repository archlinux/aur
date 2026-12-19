# Maintainer: exceptionptr <schlosser.st@proton.me>
# Written by .github/workflows/aur.yml from packaging/aur/PKGBUILD.in
# in https://github.com/exceptionptr/exilix; change it there.
pkgname=exilix-bin
pkgver=0.1.2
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
sha256sums=('1379a6c3fdfbbfbfc3fa12df962e55ae5c8dd5d673258d54892bd4b67da1b4ea')

package() {
  bsdtar -xf "exilix-release-${pkgver}.pkg.tar.zst" -C "$pkgdir" --exclude '.*'
}
