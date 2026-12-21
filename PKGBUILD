# Maintainer: dergigi <dergigi@pm.me>
pkgname=syncthing-observatory
pkgver=0.4.0
pkgrel=1
pkgdesc='Read-only dashboard for a Syncthing swarm'
arch=('any')
url='https://github.com/dergigi/syncthing-observatory'
license=('MIT' 'CC-BY-4.0')
depends=('python')
optdepends=('syncthing: local sync engine and API for the viewer and reporter')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2ed9bbb20bbbcae71b4a15746d7e738d7d17d21490d989f75ccea5e5a58e9299')

build() {
    cd "$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
