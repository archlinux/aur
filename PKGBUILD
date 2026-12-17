# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=fwts
pkgver=26.11.00
pkgrel=1
pkgdesc="Firmware Test Suite: tests for ACPI, UEFI and other firmware"
arch=('x86_64' 'aarch64')
url="https://github.com/fwts/fwts"
license=('GPL-2.0-or-later')
depends=('glib2' 'libbsd' 'dtc' 'json-c' 'pcre2' 'pciutils')
makedepends=('autoconf' 'automake' 'libtool' 'bison' 'flex' 'pkgconf')
conflicts=('fwts-git')
source=("https://github.com/fwts/fwts/releases/download/V$pkgver/fwts-V$pkgver.tar.gz")
sha256sums=('d7cdacebafafa552ed9eca41c2695ce555c3ebe97101ad1b8c14b15f99bc7250')

prepare() {
  cd fwts
  autoreconf -ivf
}

build() {
  cd fwts
  ./configure --prefix=/usr --sysconfdir=/etc
  make
}

package() {
  cd fwts
  make DESTDIR="$pkgdir" install
}
