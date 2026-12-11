# Maintainer: Luis Bocanegra <luisbocanegra17b at gmail dot com>
_gitname=plasma-wallpaper-sync
pkgname=plasma6-applets-wallpaper-sync
pkgver=0.2.0
pkgrel=1
pkgdesc="KDE Plasma widget that syncs the desktop wallpaper to all screens, lock, and login screen"
arch=('any')
url="https://github.com/luisbocanegra/plasma-wallpaper-sync"
license=('GPL-3.0-or-later')
depends=('kauth' 'kconfig' 'libplasma')
makedepends=('gcc' 'extra-cmake-modules' 'gettext')
optdepends=('plasma-login-manager: login screen support')
source=("${_gitname}-${pkgver}.tar.gz::$url/archive/v${pkgver}/${_gitname}-${pkgver}.tar.gz")
sha256sums=('9f0b92a04b32a2427315fdcc9bf20ad19e8dd76aa494ac3b41d4db41f67f3e4d')

build() {
  cd "${srcdir}/${_gitname}-$pkgver"
  cmake -B build -S .
  cmake --build build
}

package() {
  cd "${srcdir}/${_gitname}-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
}
