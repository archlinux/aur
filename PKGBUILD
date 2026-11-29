pkgname=python-fnv-hash-fast
pkgver=2.0.3
pkgrel=1
pkgdesc='Fast FNV-1a hashing for Python'
arch=('x86_64')
url='https://github.com/Bluetooth-Devices/fnv-hash-fast'
license=('MIT')
depends=('python' 'python-fnvhash')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel' 'python-poetry-core')
source=("https://files.pythonhosted.org/packages/source/f/fnv-hash-fast/fnv_hash_fast-${pkgver}.tar.gz")
sha256sums=('57b499a80ea8f7daf901aff047377264ef21577b40575183807dba37bcc00d6f')

build() {
    cd "fnv_hash_fast-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "fnv_hash_fast-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
