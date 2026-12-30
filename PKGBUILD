# Maintainer: Michael Schubert <mschu.dev at gmail>
# Contributor: Robert Knauer <robert@privatdemail.net>
# Contributor: Elena ``of Valhalla'' Grandi <elena.valhalla@gmail.com>
pkgname=pdfposter-git
_pkgname=pdfposter
pkgver=0.9.1.r8.ga5b30f1
pkgrel=2
pkgdesc="Print large posters on multiple sheets"
arch=('any')
url="https://pdfposter.readthedocs.io"
license=('GPL-3.0-or-later')
depends=('python-pypdf')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
options=(!emptydirs)
source=(git+https://gitlab.com/pdftools/pdfposter.git
        pypdf-7.patch)
sha256sums=('SKIP'
            'f58e7c45d9e82e607ae91e75fc322bdc721eaff613bf04b92eb1cf8407dcdde2')

pkgver() {
  cd "$_pkgname"
  git describe --long | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$srcdir/$_pkgname"
  patch -Np1 -i "$srcdir/pypdf-7.patch"
}

build() {
  cd "$srcdir/$_pkgname"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$_pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
