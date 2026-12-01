# Maintainer: vasilews <vasilyshvyrev@gmail.com>

pkgname=libfprint-fpc-a921-git
pkgver=1.94.9.r1844.g35af2e2
pkgrel=1
pkgdesc='Library for fingerprint readers with FPC A921 (10a5:a921) support'
arch=('x86_64')
url='https://github.com/vasilews/libfprint'
license=('LGPL-2.1-or-later')
groups=('fprint')
depends=(
  'gcc-libs'
  'glib2'
  'glibc'
  'libgudev'
  'libgusb'
  'opencv'
  'openssl'
  'pixman'
)
makedepends=(
  'cmake'
  'git'
  'glib2-devel'
  'meson'
  'systemd'
)
optdepends=(
  'fprintd: D-Bus service and tools for fingerprint enrollment and verification'
)
provides=(
  'libfprint'
  'libfprint-2.so=2-64'
)
conflicts=(
  'libfprint'
  'libfprint-git'
)
source=("$pkgname::git+https://github.com/vasilews/libfprint.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"

  printf '%s.r%s.g%s' \
    "$(sed -n "s/^[[:space:]]*version: '\([^']*\)',/\1/p" meson.build | head -n 1)" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  # Arch currently ships OpenCV 5 (opencv5.pc), while upstream checks
  # for opencv4 only. Accept either version; the driver code is compatible.
  if ! grep -q "dependency('opencv4', required: false)" "$pkgname/meson.build"; then
    echo "opencv4 dependency line not found; update prepare()" >&2
    return 1
  fi

  sed -i "s|dependency('opencv4', required: false)|dependency('opencv4', required: false)\n        if not opencv_dep.found()\n            opencv_dep = dependency('opencv5', required: false)\n        endif|" "$pkgname/meson.build"
}

build() {
  meson setup build "$pkgname" \
    --prefix=/usr \
    -Ddrivers=all \
    -Ddoc=false \
    -Dintrospection=false \
    -Dinstalled-tests=false

  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}
