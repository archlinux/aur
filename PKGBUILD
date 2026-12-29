# Maintainer: Peter Mattern <pmattern at arcor dot de>

_pkgbase=pappl-retrofit
pkgbase=$_pkgbase-git
pkgname=("$pkgbase" 'legacy-printer-app-git')
pkgver=1.0b3.r71.g55d1923
pkgrel=1
arch=('x86_64' 'aarch64')
url="https://github.com/OpenPrinting/${_pkgbase}"
license=('Apache-2.0')
makedepends=('git' 'libppd-git' 'pappl-git')
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd ${_pkgbase}
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd ${_pkgbase}
  ./autogen.sh
  ./configure --prefix=/usr --sbindir=/usr/bin --localstatedir=/var --enable-legacy-printer-app-as-daemon
}

build() {
  cd ${_pkgbase}
  make
}

#check() {
#  cd ${_pkgbase}
#  make check
#}

package_pappl-retrofit-git() {
  pkgdesc="PPD/Classic CUPS driver retro-fit Printer Application Library"
  depends=('libppd-git' 'pappl-git')
  provides=("${pkgname%-git}")
  conflicts=("${pkgname%-git}")

  cd ${_pkgbase}
  make DESTDIR="${pkgdir}/" install
  rm -R "${pkgdir}"/{usr/{bin,lib/{legacy-printer-app,systemd},share/{legacy-printer-app,man}},var}
}

package_legacy-printer-app-git() {
  pkgdesc="Printer Application providing access to legacy printer drivers"
  depends=('pappl-retrofit-git')
  optdepends=('avahi: announce printers handled by the Printer Application')
  provides=("${pkgname%-git}")
  conflicts=("${pkgname%-git}")

  cd ${_pkgbase}
  make DESTDIR="${pkgdir}/" install
  # man1 is empty so far
  rm -R "${pkgdir}"/usr/{include,lib/{pkgconfig,libpappl*},share/{doc,man/man1}}
}
