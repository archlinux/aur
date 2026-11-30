# Contributor: Jonas Lähnemann <jonas at pdi-berlin dot de>
# Maintainer: Jonas Lähnemann <jonas at pdi-berlin dot de>
# Maintainer: Joshua Taillon <jat255 AT gmail DOT com>
#
pkgname=python-hyperspy-gui-ipywidgets
pkginst=hyperspy_gui_ipywidgets
pkgver=2.2.0
pkgrel=1
pkgdesc="ipywidgets (jupyter) GUI elements for HyperSpy" 
arch=('any')
url="https://github.com/hyperspy/hyperspy_gui_ipywidgets"
license=('GPL-3.0-or-later')

depends=('python-hyperspy>=2.6.0'
         'python-ipywidgets>=8.0'
         'python-link-traits'
         'python-ipympl' # for convenience
         )

#optdepends=()

makedepends=('python-setuptools>=77'
             'python-setuptools-scm>=8'
             'python-wheel'
             'python-build'
             'python-installer'
             )

replaces=('hyperspy-gui-ipywidgets')
conflicts=('hyperspy-gui-ipywidgets')
provides=('hyperspy-gui-ipywidgets')

source=(https://github.com/hyperspy/hyperspy_gui_ipywidgets/archive/v$pkgver.tar.gz)

build() {
  cd "$srcdir/$pkginst-$pkgver"
  export SETUPTOOLS_SCM_PRETEND_VERSION=$pkgver
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$pkginst-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}

sha256sums=('eba09a495505cbfbfab2500c192f1e674cb3abb24c129621791723ea77814803')
