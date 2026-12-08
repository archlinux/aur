# Maintainer: FuzzyCheese
# Co-maintainer: f4iey
pkgname=wfview-git
pkgver=r4033.5fd2c828
pkgrel=1
pkgdesc="Interface for Icom transceivers"
arch=('x86_64' 'aarch64')
url="https://wfview.org/"
license=('GPL-3.0-only')
depends=('qt6-base' 'qt6-declarative' 'qt6-serialport' 'qt6-multimedia'
         'qt6-websockets' 'qt6-svg' 'opus' 'portaudio' 'rtaudio' 'libpulse'
         'hidapi' 'systemd-libs' 'hicolor-icon-theme')
makedepends=('git' 'eigen')
optdepends=('qt6-wayland: native Wayland support')
provides=('wfview')
conflicts=('wfview')
source=("git+https://github.com/wf-group/wfview.git")
sha256sums=('SKIP')

pkgver() {
  cd "wfview"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "wfview"
  mkdir -p build
  cd build
  qmake6 ../wfview.pro PREFIX=/usr
  make
}

package() {
  cd "wfview/build"
  make INSTALL_ROOT="$pkgdir" install
}
