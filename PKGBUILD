# Maintainer: cam <cam@legitbiz.xyz>
pkgname=doxxx
pkgver=1.7.0.2
pkgrel=1
pkgdesc="OSINT CLI and MCP server for email, username, and phone intelligence"
arch=('any')
url="https://github.com/legitbizXYZ/doxxx"
license=('MIT')
depends=('python' 'python-colorama' 'python-curl_cffi' 'python-httpx' 'python-phonenumbers' 'python-rich' 'python-socksio')
makedepends=('python-build' 'python-flit-core' 'python-installer' 'python-wheel')
source=("doxxx-1.7.0.2.tar.gz::https://github.com/legitbizXYZ/doxxx/archive/refs/tags/v1.7.0.2.tar.gz")
sha256sums=('63da41d2553172bf7c7bd4dc0ba1a1339be2062a881ecc12809771b136971d17')

build() {
    cd "doxxx-1.7.0.2"
    python -m build --wheel --no-isolation
}

package() {
    cd "doxxx-1.7.0.2"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/doxxx/LICENSE"
    install -Dm0644 README.md "$pkgdir/usr/share/doc/doxxx/README.md"
}
