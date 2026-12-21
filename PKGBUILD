# Maintainer: dergigi <dergigi@pm.me>
pkgname=syncthing-observatory
pkgver=0.2.0
pkgrel=1
pkgdesc='Read-only dashboard for a Syncthing swarm'
arch=('any')
url='https://github.com/dergigi/syncthing-observatory'
license=('MIT' 'CC-BY-4.0')
depends=('python')
optdepends=('syncthing: local sync engine and API for the viewer and reporter')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3431fdc8031394a6ef768ad33f18b2623865e6a268ae4044ee34361d27c8b1ee')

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
