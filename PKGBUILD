# Maintainer: Antonio Rojas <arojas@archlinux.org>

pkgname=sagemath-doc-git
pkgver=11.0.beta8.r0.g82c3b42bdf6
pkgrel=1
pkgdesc='HTML documentation for SageMath'
arch=(any)
url='http://www.sagemath.org'
license=(GPL-2.0-or-later)
depends=(mathjax
         python-pplpy)
makedepends=(boost
             cython
             git
             meson
             python-docutils
             python-jupyter-client
             python-jupyter-sphinx
             python-pkgconfig
             python-pyzmq
             python-sphinx-copybutton
             python-sphinx-furo
             python-sphinx-inline-tabs
             python-sphinxcontrib-bibtex
             sagemath-git)
conflicts=(sagemath-doc)
provides=(sagemath-doc)
source=(git+https://github.com/sagemath/sage)
sha256sums=('SKIP')
options=(!strip) # nothing to strip, save packaging time

pkgver() {
  cd sage
  git describe --long --tags | sed -r 's/([^-]*-g)/r\1/;s/-/./g'
}

prepare() {
  cd sage
}

build() {
  meson setup build sage
  meson compile -C build doc-html
}

package() {
  mkdir -p "$pkgdir"/usr/share/doc/sage
  cp -r build/src/doc/html "$pkgdir"/usr/share/doc/sage

# Replace duplicated files by symlinks (Gentoo)
  cd "$pkgdir"/usr/share/doc/sage
  mv html/en/_static{,.tmp}
  for _dir in `find -name _static` ; do
    rm -r $_dir
    ln -s /usr/share/doc/sage/html/en/_static $_dir
  done
  mv html/en/_static{.tmp,}
}
