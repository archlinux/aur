# Maintainer: Kurt McAlpine <kurt at linux dot com>
# Maintainer: Fermín Olaiz <fermin@olaiz.net>
# Contributor: Michael Zimmermann <sigmaepsilon92@gmail.com>
# Contributor: Emil Renner Berthing <aur@esmil.dk>
# Contributor: yhfudev <yhfudev ta gmail dot com>
# Contributor: veox <veox ta wemakethings dot net>
# Contributor: Nick Østergaard <oe.nick at gmail dot com>
# Contributor: Bartłomiej Piotrowski <bpiotrowski@archlinux.org>
# Contributor: Matthias Bauch <matthias.bauch@gmail.com>
# Contributor: Laszlo Papp <djszapi2 at gmail com>
# Contributor: Samuel Tardieu <sam@rfc1149.net>

pkgname=openocd-esp32
_pkgver=v0.12.0-esp32-20260831
pkgver="${_pkgver//-/_}"
pkgrel=1
pkgdesc='Fork of OpenOCD that has ESP32 support'
arch=('i686' 'x86_64' 'arm')
url='https://github.com/espressif/openocd-esp32'
license=('GPL-2.0-or-later')
depends=('libftdi' 'libftdi-compat' 'libusb' 'libusb-compat' 'hidapi' 'jimtcl')
makedepends=('git' 'automake>=1.11' 'autoconf' 'libtool' 'tcl')
options=(!strip)
source=("$pkgname-$pkgver::git+https://github.com/espressif/openocd-esp32.git#tag=${pkgver//_/-}")
sha256sums=('db8e8ceebcbd0295fce9a6821c53af17f8df59ae2a7c6f99487904c932e59598')

pkgver() {
  cd "$srcdir/$pkgname-$pkgver"
  local ver="$(cat configure.ac | grep AC_INIT | cut -d'[' -f3 | cut -d']' -f1)"
  local rev="$(./guess-rev.sh)"
  echo "${pkgver//-/_}"
}

prepare() {
  cd "$srcdir/$pkgname-$pkgver"
  git submodule init
  git submodule update
  ac_init_version=$(echo $pkgver | cut -d'_' -f1)
  sed -i 's/AC_INIT(\[openocd\], \[ \],/AC_INIT([openocd], ['"$ac_init_version"'],/g' configure.ac
}

build() {
  cd "$srcdir/$pkgname-$pkgver"

  ./bootstrap
  ./configure \
    --prefix=/usr \
    --program-suffix=-esp32 \
    --disable-werror \
    --with-gnu-ld

  make pkgdatadir="/usr/share/$pkgname"
}

package() {
  cd "$srcdir/$pkgname-$pkgver"

  make pkgdatadir="/usr/share/$pkgname" DESTDIR="$pkgdir" install

  rm -r "$pkgdir/usr/share/info"

  # Compatibility: between 2021 and 2026 the binary was accidentally installed as
  # openocd-esp32openocd. Keep that name working for a while; drop in a later release.
  ln -s openocd-esp32 "$pkgdir/usr/bin/openocd-esp32openocd"
}
