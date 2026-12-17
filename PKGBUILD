# Maintainer: Glucy2 <glucy-2@outlook.com>
# Contributor: lrwy <lrwy@users.noreply.github.com>
# Contributor: BlueApple233 <blueapple233_@outlook.com>

pkgname=libfprint-omsmoc
pkgver=1.94.100
pkgrel=1
pkgdesc='Library for fingerprint readers, with the Jiangxi OMS match-on-chip driver (33a7:2388)'
arch=('x86_64' 'aarch64')
url='https://github.com/linruowuyin/OMS-fingerprint-linux'
license=('LGPL-2.1-or-later')
groups=('fprint')
depends=(
  'glib2'
  'glibc'
  'libgcc'
  'libgudev'
  'libgusb'
  'openssl'
  'pixman'
)
makedepends=(
  'cairo'
  'glib2-devel'
  'gobject-introspection'
  'meson'
  'ninja'
)
provides=(
  "libfprint=$pkgver"
  'libfprint-2.so=2-64'
)
conflicts=('libfprint>=1.90')
options=('!emptydirs')
source=(
  "https://gitlab.freedesktop.org/libfprint/libfprint/-/archive/v${pkgver}/libfprint-v${pkgver}.tar.gz"
  "libfprint-omsmoc-${pkgver}.patch::https://raw.githubusercontent.com/linruowuyin/omsmoc-patches/v${pkgver}/omsmoc-driver.patch"
  '70-oms-fingerprint.rules'
)
sha256sums=(
  'edc90e02f330a7595ceaf37f2c6ec32ed43541347fe936d3273b0bb2524fd19c'
  '181e3ab5d960e07763dcd45c271ef9b154a5ee7ba37a4e83320248a34b6979f2'
  '85a6b1e3ef4072a7c5095a0005649c1fff6dfd31779124e9fc228e01e08e2cd6'
)

prepare() {
  cd "libfprint-v${pkgver}"
  patch -Np1 -i "$srcdir/libfprint-omsmoc-${pkgver}.patch"
}

build() {
  export CFLAGS+=" -ffile-prefix-map=$srcdir=."
  export CXXFLAGS+=" -ffile-prefix-map=$srcdir=."

  arch-meson "libfprint-v${pkgver}" build \
    -D drivers=default \
    -D doc=false \
    -D gtk-examples=false \
    -D installed-tests=false \
    -D udev_rules=enabled \
    -D udev_hwdb=enabled
  meson compile -C build

  # Scrub hardcoded build directory from generated test emulation header
  local emulation_header='build/tests/fpi-test-emulation.h'
  if [[ -f "$emulation_header" ]]; then
    local build_dir
    build_dir=$(sed -n 's|^#define FPI_EMULATION_HELPER_BUILDDIR "\(.*\)"$|\1|p' "$emulation_header")
    if [[ -n "$build_dir" ]]; then
      sed -i "s|$build_dir|/usr/lib/libfprint-2-tests|" "$emulation_header"
      meson compile -C build
    fi
  fi
}

check() {
  meson test -C build omsmoc-proto --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
  install -Dm644 "$srcdir/70-oms-fingerprint.rules" \
    "$pkgdir/usr/lib/udev/rules.d/70-oms-fingerprint.rules"
}
