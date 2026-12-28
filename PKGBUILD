# Maintainer: リェンーゆく <teamworks1732@gmail.com>

pkgname=libfprint-focaltech-moh
_pkgname=libfprint
pkgver=1.94.100
pkgrel=1
pkgdesc="EXPERIMENTAL Focaltech MoH support"
url="https://https://fprint.freedesktop.org/"
arch=('x86_64')
license=('LGPL-2.1-or-later')
depends=('libgcc' 'glib2' 'glibc' 'libgudev' 'libgusb' 'openssl' 'pixman')
makedepends=('git' 'glib2-devel' 'gobject-introspection' 'gtk-doc' 'meson' 'python-cairo' 'python-gobject' 'systemd')
checkdepends=('cairo' 'umockdev')
provides=('libfprint-2.so' "libfprint=$pkgver")
conflicts=('libfprint')
groups=('fprint')
source=("git+https://gitlab.freedesktop.org/libfprint/libfprint.git#tag=v$pkgver"
        '0001-focaltech-moh-support.patch'
        '0002-focaltech-moh-add-more-pids.patch'
        '0003-focaltech-moh-experimental.patch')
sha256sums=('18fcee9ffb2adb9ba2ea229850e9266d0bcad2df5fad556beffce6c8ba84f192'
            '1b931a050637989e17f5bc10e7977bff577cf77b09b06c9373be7579f06562fd'
            'c990148949781d7b95e064e647b93b3274b2e342d3f5f3e4b505edbc4efc60bb'
            '730c0d2402200e343da642230d6c48ae1102c1404c364d5656c7ad035cb2320c')

prepare() {
  cd $_pkgname
  git apply "$srcdir/0001-focaltech-moh-support.patch"
  git apply "$srcdir/0002-focaltech-moh-add-more-pids.patch"
  git apply "$srcdir/0003-focaltech-moh-experimental.patch"
}

build() {
  local meson_options=(
    # Add virtual drivers for integration tests (e.g. in fprintd)
    -D drivers=all

    -D installed-tests=false
  )

  arch-meson $_pkgname build "${meson_options[@]}"
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
}
