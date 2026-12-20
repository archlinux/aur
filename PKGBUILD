# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=time-decode
pkgver=11.0.0
pkgrel=1
pkgdesc="Decode and encode timestamps in many formats for digital forensics"
arch=('any')
url="https://github.com/digitalsleuth/time_decode"
license=('MIT')
depends=('python' 'python-bbpb' 'python-colorama' 'python-prettytable' 'python-tzdata' 'python-ulid')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=('python-pyqt6: graphical interface')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('160056b6370d3699f97ba36841add235536aa02e366e07d17ae4b7a6ca5c7e59')

build() {
  cd "time_decode-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "time_decode-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 README.md REFERENCES.md TYPES.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
