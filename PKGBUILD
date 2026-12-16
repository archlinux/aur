# Maintainer: cam <cam@legitbiz.xyz>
pkgname=govint
pkgver=0.1.0
pkgrel=1
pkgdesc="Public-records OSINT: pivot across SEC, sanctions, contracts, FEC, LEI, and FAA data"
arch=('any')
url="https://github.com/legitbizXYZ/govint"
license=('MIT')
depends=('python' 'python-httpx' 'python-networkx' 'python-pypdf' 'python-rapidfuzz' 'python-rich' 'python-typer')
makedepends=('python-build' 'python-installer' 'python-uv-build' 'python-wheel')
source=("govint-0.1.0.tar.gz::https://github.com/legitbizXYZ/govint/archive/40037c202496c7b3397c234bb9356b8b2b6f96ac.tar.gz")
sha256sums=('e75af76bcf3285f70dd9d3d926d46ee67b643519b35cd643bfc94fe7dafe2675')

build() {
    cd "govint-40037c202496c7b3397c234bb9356b8b2b6f96ac"
    python -m build --wheel --no-isolation
}

package() {
    cd "govint-40037c202496c7b3397c234bb9356b8b2b6f96ac"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/govint/LICENSE"
    install -Dm0644 README.md "$pkgdir/usr/share/doc/govint/README.md"
}
