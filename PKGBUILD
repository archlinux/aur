# Maintainer: Patrick McCarty <pnorcks at gmail dot com>

pkgname=('verovio' 'python-verovio')
pkgbase=verovio
pkgver=6.5.0
pkgrel=3
pkgdesc="A music notation engraving library"
arch=(x86_64)
url="https://www.verovio.org"
license=('LGPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++')
makedepends=('cmake' 'python-build' 'python-installer' 'python-scikit-build-core' 'python-wheel' 'swig')
source=("https://github.com/rism-digital/verovio/archive/version-$pkgver/$pkgname-$pkgver.tar.gz"
  resource-path.patch
  system-swig.patch)
sha256sums=('9a95980411f71cbf13e6a6f96bbd799768445819c4f17e33708158d16c19b52a'
            '9e753f91b2da85dc7fb6e1fe36d8d3de85957ed91d331a1e4b65af121415b50f'
            '8b547b9bdaa0f9c3903bd7cb419d44f49aebd40d715e5fbe45a850db6d381cd9')

prepare() {
  cd "$pkgbase-version-$pkgver"
  patch -p1 -i "$srcdir/resource-path.patch"
  patch -p1 -i "$srcdir/system-swig.patch"
}

build() {
  cd "$pkgbase-version-$pkgver"

  # FIXME: See if a shared build directory could be used for both the library
  # and cli builds.

  # (a) Build shared library
  cmake -B build-lib -S ./cmake \
    -DCMAKE_BUILD_TYPE='None' \
    -DCMAKE_INSTALL_PREFIX='/usr' \
    -Wno-author \
    -DBUILD_AS_LIBRARY='On'

  make -C build-lib --output-sync

  # (b) Build cli
  cmake -B build-cli -S ./cmake \
    -DCMAKE_BUILD_TYPE='None' \
    -DCMAKE_INSTALL_PREFIX='/usr' \
    -Wno-author \
    -UBUILD_AS_LIBRARY

  make -C build-cli --output-sync

  # (c) Build python bindings
  #
  # FIXME: The cmake build configures a swig-generated static library to
  # install to /usr/bin, so use the python toolchain for builds, which yields a
  # shared library instead, and a correct install location. The downside is
  # that parallelized builds are not possible with this approach (limitation of
  # build_ext in setuptools).
  python -m build --wheel --no-isolation
}

package_verovio() {
  pkgdesc="A music notation engraving library (CLI and library)"
  cd "$pkgbase-version-$pkgver"
  # FIXME: Determine why the library and binary are relinked during install
  make DESTDIR="$pkgdir/" -C build-lib install
  make DESTDIR="$pkgdir/" -C build-cli install
}

package_python-verovio() {
  pkgdesc="A music notation engraving library (Python bindings)"
  depends=('verovio' 'glibc' 'libgcc' 'libstdc++' 'python')
  cd "$pkgbase-version-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl

  sitedir=$(python -c 'import sys; print(sys.path[-1])')
  pkg_sitedir="$pkgdir/$sitedir/verovio"

  # Data files not needed here (see resource-path.patch)
  rm -rvf "$pkg_sitedir"/data

  # Some adjustments for PEP-517 build that are not needed for the traditional
  # build invoking setup.py
  if [[ ! -f "$pkg_sitedir"/verovio.py ]]; then
    install -vm 644 ./bindings/python/verovio.py "$pkg_sitedir"/
  fi
  rm -vf "$pkg_sitedir"/setup.py

  # No need for these pycache files, so just remove them
  rm -rvf "$pkg_sitedir"/__pycache__
}


# vi: ft=sh et sw=2 sts=2
