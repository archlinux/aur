# Maintainer: TheElevatedOne <adam.mlady@elevated.red>

pkgname=sda-gtk4-git
_pkgname=sda-gtk4
pkgver=0.1.0_r2_g33cd27d
pkgrel=2
pkgdesc='Choose which application opens which type of file: a GTK 4 rewrite of selectdefaultapplication (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/TheElevatedOne/selectdefaultapplication-gtk4'
license=('GPL-3.0-or-later')
depends=('libgcc' 'libstdc++' 'glibc' 'glib2' 'gtk4' 'shared-mime-info')
makedepends=('git' 'cmake' 'pkgconf')
optdepends=('desktop-file-utils: mimeinfo.cache, the order of applications that are nobody'"'"'s default')
provides=('sda-gtk4')
conflicts=('sda-gtk4')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  # The older tags in the history (v2.1) are those of the Qt program this was forked from.
  git describe --tags --long --abbrev=7 --match '[0-9]*' | sed 's/\([^-]*-g\)/r\1/;s/-/_/g'
}

build() {
  cmake -B build -S "$_pkgname" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -Wno-dev
  cmake --build build
}

check() {
  ./build/sda-gtk4 --self-test=core
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  cd "$_pkgname"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
