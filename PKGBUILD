# Maintainer: Ayad Seghiri <seghiri.ayad@univ-khenchela.dz>
pkgname=python-tornet
pkgver=2.2.2
pkgrel=1
pkgdesc="Rotate Tor exit IPs and check them through Tor's SOCKS proxy"
arch=('any')
url="https://github.com/ayadseghairi/tornet"
license=('MIT')
depends=('python' 'python-requests' 'python-pysocks' 'tor')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
source=("https://files.pythonhosted.org/packages/source/p/python-tornet/python_tornet-${pkgver}.tar.gz")
sha256sums=('79aa34729542cbacc27142f6d3266f2f8d7b0b14e628c7205925801142afe9b4')

build() {
    cd "python_tornet-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "python_tornet-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
