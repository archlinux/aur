# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=tuxsuite
pkgver=1.46.3
pkgrel=3
pkgdesc="A command-line client for TuxSuite services"
arch=('any')
url="https://docs.tuxsuite.com/"
license=('MIT')
depends=('python' 'python-attrs' 'python-requests' 'python-yaml' 'python-voluptuous' 'b4')
optdepends=('tuxmake: run build plans locally'
            'tuxrun: run test plans locally')
makedepends=('python-build' 'python-installer' 'python-flit-core')
checkdepends=('python-pytest' 'python-pytest-mock' 'mailcap')
source=("https://files.pythonhosted.org/packages/source/t/tuxsuite/tuxsuite-$pkgver.tar.gz")
sha256sums=('d5f9c9368c945d0071e275bf06d8d15eca57799ffccbe4bc2077dc970222bdd3')


build() {
    cd "$srcdir/$pkgname-$pkgver"
    # upstream pins flit-core<4 and lists b4 as a build requirement; Arch ships flit-core 4
    python -m build --wheel --no-isolation --skip-dependency-check
}

check() {
    cd "$srcdir/$pkgname-$pkgver"
    export PYTHONPATH="$srcdir/$pkgname-$pkgver:$PYTHONPATH"
    # test_api_v1.py needs flask_restful, which is not in the Arch repos
    pytest --ignore=test/test_api_v1.py
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}

