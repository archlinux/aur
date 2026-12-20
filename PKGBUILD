# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=ufo-core
pkgver=0.17.0
pkgrel=1
pkgdesc='OpenCL framework for streaming scientific image processing'
arch=(x86_64)
url=https://github.com/ufo-kit/ufo-core
license=(LGPL-3.0-or-later)
depends=(glibc glib2 json-glib ocl-icd python)
makedepends=(meson glib2-devel opencl-headers gobject-introspection bash-completion)
checkdepends=(pocl libtiff)
source=('ufo-core-0.17.0.tar.gz::https://github.com/ufo-kit/ufo-core/archive/refs/tags/v0.17.0.tar.gz'
        'ufo-filters-0.17.0.tar.gz::https://github.com/ufo-kit/ufo-filters/archive/refs/tags/v0.17.0.tar.gz')
sha256sums=(903d3a9669b2e47026f033687d2f07c321ad68201a73291d670c1f452105d35b
            caf4c16a3870596604dfe226102c9727efaa60f74e010ba38ff55da6917409df)

prepare() {
  mv ufo-core-0.17.0 source
}

build() {
  arch-meson source build -Dwith_tests=true
  meson compile -C build
}

check() {
  export POCL_MAX_PTHREAD_COUNT=4
  # The scheduler unit test loads the OpenCL filter. Build it against a staged
  # core to avoid a circular package dependency.
  meson install -C build --destdir "$srcdir/stage"
  export PKG_CONFIG_PATH="$srcdir/stage/usr/lib/pkgconfig"
  sed -i "s|^prefix=/usr|prefix=$srcdir/stage/usr|" "$PKG_CONFIG_PATH/ufo.pc"
  export LD_LIBRARY_PATH="$srcdir/stage/usr/lib"
  arch-meson ufo-filters-0.17.0 filters
  meson compile -C filters
  export UFO_PLUGIN_PATH="$srcdir/filters/src"
  export UFO_KERNEL_PATH="$srcdir/ufo-filters-0.17.0/src/kernels"
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
}
