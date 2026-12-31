# Maintainer: Benny <mail2benny@gmail.com>
pkgname=plasma-netbird
pkgver=0.1.0
pkgrel=1
# The settings page uses an interface that plasma-nm can change in any release.
_plasma_nm=6.8.4
pkgdesc='NetBird connections in NetworkManager and the Plasma network applet, without the NetBird daemon'
arch=(x86_64)
url='https://github.com/originalsouth/plasma-netbird'
license=(BSD-3-Clause)
depends=(dbus glibc kcoreaddons ki18n kwidgetsaddons libgcc libstdc++ networkmanager
         networkmanager-qt "plasma-nm=$_plasma_nm" prison qt6-base sh systemd)
optdepends=('xdg-utils: open the login page from the command line')
makedepends=(cmake extra-cmake-modules go)
options=(!debug)
install=plasma-netbird.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('04c7fe5e18fa3b5056584f629437d4d1adf66b8d09a16040b119e3a2573e8f50')

prepare() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir/go" GOFLAGS=-modcacherw GOTOOLCHAIN=local
  make vendor
}

build() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir/go" GOFLAGS=-modcacherw GOTOOLCHAIN=local
  make
}

check() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir/go" GOFLAGS=-modcacherw GOTOOLCHAIN=local
  CGO_ENABLED=0 go test ./service
  ctest --test-dir build/plasma --output-on-failure
}

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" install
}
