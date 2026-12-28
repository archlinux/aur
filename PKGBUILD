pkgname=('phono3py')
pkgver=4.16.0
pkgrel=1
pkgdesc="A simulation package of phonon-phonon interaction related properties"
arch=('any')
url="https://github.com/phonopy/phono3py"
license=('BSD-3-Clause')
depends=(
    'python-phonopy>=4.16.0'
    'python-phonopy<4.17.0'
    'phonors>=0.10.0'
    'phonors<0.11'
    'python-scipy'
)
makedepends=(
    git
    python-build
    python-installer
    'python-setuptools>=77'
    python-setuptools-scm
)

source=("git+https://github.com/phonopy/phono3py.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
    cd "$srcdir/phono3py"
    python -m build --wheel --no-isolation --outdir "$srcdir/dist"
}

package() {
    cd "$srcdir/phono3py"
    python -m installer --destdir="$pkgdir" "$srcdir/dist/phono3py-$pkgver-"*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
