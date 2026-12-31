# Maintainer: SpeeNotPee <heckingmaster666@gmail.com>
#pigment-launcher but already compiled. github actions builds the tarball from the release tag:
#https://github.com/SpeeNotPee/Pigment/blob/main/.github/workflows/release.yml
pkgname=pigment-launcher-bin
pkgver=0.2.6
pkgrel=1
pkgdesc="Roblox launcher and manager for Linux (drives the Sober runtime) — prebuilt"
#sober dropped arm in sept 2026, so x86_64 is the only arch that can actually run roblox
arch=('x86_64')
url="https://github.com/SpeeNotPee/Pigment"
license=('MIT')
depends=('gtk4' 'libadwaita')
provides=("pigment-launcher=$pkgver")
conflicts=('pigment-launcher')
optdepends=('flatpak: required to install and run the Sober runtime'
            'xdg-utils: to set Pigment as the default roblox:// handler'
            'kservice: kbuildsycoca6, refreshes KDE menus after a handler change')
#nothing gets compiled here, so theres no debug info to split out
options=('!debug')
install=pigment-launcher-bin.install
source=("$url/releases/download/v$pkgver/pigment-launcher-$pkgver-x86_64.tar.gz")
sha256sums=('41009ffb3ef211e41bc911e2ced1730fa2529556e33ceff7e806582e7f7f1505')

package() {
  cp -a usr "$pkgdir/"
}
