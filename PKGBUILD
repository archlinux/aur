# Maintainer: Joshua Su <i@joshua.su>
# Recipe from https://github.com/feraxtx/libfprint-10a5-a920
# Upstream maintainer: feraxhp <feraxhp+gh@gmail.com>

pkgname=honor-fmbp-libfprint-10a5-a920
pkgver=1.95.100
pkgrel=1
pkgdesc='libfprint with FPC 10a5:a920 support'
arch=('x86_64')
url='https://github.com/feraxtx/libfprint-10a5-a920'
license=('LGPL-2.1-or-later')
groups=('fprint')
depends=(
  'glib2'
  'glibc'
  'libgcc'
  'libgudev'
  'libgusb'
  'libstdc++'
  'opencv'
  'openssl'
  'pixman'
)
makedepends=(
  'git'
  'glib2-devel'
  'gobject-introspection'
  'meson'
  'ninja'
  'python-cairo'
  'python-gobject'
  'systemd'
  'doctest'
)
checkdepends=('cairo' 'umockdev')
optdepends=('fprintd: D-Bus daemon and PAM module for fingerprint readers')
provides=('libfprint=1.95.100' 'libfprint-2.so')
conflicts=('libfprint')
source=("$pkgname::git+https://github.com/feraxtx/libfprint-10a5-a920.git#tag=v$pkgver")
sha256sums=('SKIP')

build() {
  arch-meson "$srcdir/$pkgname" build \
    -D drivers=all \
    -D doc=false \
    -D installed-tests=false \
    -D udev_hwdb=enabled
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs --no-suite libfprint:data
  meson test -C build --print-errorlogs udev-hwdb
}

package() {
  DESTDIR="$pkgdir" meson install -C build
}

conflicts+=('honor-fmbp-libfprint-1c7a-05aa' 'honor-fmbp-libfprint-sdcp')
