# Maintainer: Rory Healy <aur at roryhealy dot dev>

_pkgname=opentmux
pkgname=${_pkgname}-git
pkgver=v0.2.r10.063963ef
pkgrel=1
url="https://codeberg.org/opentmux/opentmux"
arch=('x86_64')
license=('BSD-2-Clause' 'BSD-3-Clause' 'ISC')
depends=('glibc' 'ncurses' 'libevent' 'libutempter' 'systemd-libs' 'libsixel')
makedepends=('git' 'lowdown')
provides=("tmux=${pkgver#*_}")
conflicts=('tmux')
source=('git+https://codeberg.org/opentmux/opentmux.git')
sha256sums=('SKIP')

pkgver() {
  cd ${_pkgname}
  printf "%s" "$(git describe --long | sed 's/\([^-]*-\)g/r\1/;s/-/./g')"
}

prepare() {
  cd ${_pkgname}
  ./autogen.sh
}

build() {
  cd ${_pkgname}
  ./configure \
  	--prefix=/usr \
  	--enable-utempter \
  	--enable-systemd \
  	--enable-sixel
  make
}

package() {
  cd ${_pkgname}

  make DESTDIR="${pkgdir}" install
  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  sed -n '2,14p' compat/daemon-darwin.c > "${pkgdir}/usr/share/licenses/${pkgname}/ISC-LICENSE"
  sed -n '18,45p' compat/daemon-darwin.c > "${pkgdir}/usr/share/licenses/${pkgname}/BSD-2-Clause-LICENSE"
  sed -n '5,33p' compat/bitstring.h > "${pkgdir}/usr/share/licenses/${pkgname}/BSD-3-Clause-LICENSE"
}
