# Contributor: Jonas Lähnemann <jonas at pdi-berlin dot de>
# Maintainer: Jonas Lähnemann <jonas at pdi-berlin dot de>
pkgname=python-exspy
pkgshort=exspy
pkgver=0.4.0
pkgrel=1
pkgdesc="Analysis of EDS and EELS data with HyperSpy"
arch=('any')
url="http://hyperspy.org/exspy"
license=('GPL-3.0-or-later')

depends=('python'
         'python-dask'
         'python-hyperspy>=2.6.0'
         'python-matplotlib'
         'python-numpy'
         'python-pint'
         'python-pooch'
         'python-prettytable'
         'python-requests'
         'python-scipy'
         'python-traits'
         )

optdepends=('python-hyperspy-gui-ipywidgets>=2.1.0: GUI components for Jupyter' # AUR
            'python-hyperspy-gui-traitsui>=2.1.0: GUI components for desktop'  # AUR
            'python-numexpr: speed'
             )


makedepends=('python-setuptools>=77'
             'python-setuptools-scm>=8'
             'python-wheel'
             'python-build'
             'python-installer'
             )

checkdepends=('python-pytest>=5.0'
              'python-pytest-cov>=2.8.1'
              'python-pytest-mpl'
              'python-pytest-xdist'
             )

provides=('exspy')

source=(https://github.com/hyperspy/$pkgshort/archive/v$pkgver.tar.gz)

build() {
  cd "$srcdir/$pkgshort-$pkgver"
  export SETUPTOOLS_SCM_PRETEND_VERSION=$pkgver
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$pkgshort-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}

sha256sums=('cb6aacc33bd47d0f93b4a5de5644c8a0dc08c40ebf37dc5142a2637739930cda')
