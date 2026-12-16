# Maintainer: Fermín Olaiz <fermin@olaiz.net>
# Contributor: AdrianoML <adriano.lols@gmail.com>
# Contributor: Cazzoo <caz.san@gmail.com>
# Contributor: ZekeSulastin <zekesulastin@gmail.com>

pkgname=jstest-gtk-git
pkgver=0.1.0.r163.gd910b1c
pkgrel=2
pkgdesc="A simple GTK3-based joystick tester and calibrator"
arch=('x86_64')
url="https://github.com/Grumbel/jstest-gtk"
license=('GPL-3.0-or-later')
depends=('atkmm' 'cairomm' 'glibc' 'glibmm' 'gtkmm3' 'hicolor-icon-theme' 'libgcc'
         'libsigc++' 'libstdc++' 'systemd-libs')
makedepends=('git' 'cmake')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
_gitname="jstest-gtk"
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_gitname"
  git describe --long --tags | sed -r 's/^v//;s/([^-]*-g)/r\1/;s/-/./g'
}

build() {
  cmake -B build -S "$_gitname" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
