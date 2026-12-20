# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=python-bbpb
pkgver=1.4.2
pkgrel=1
pkgdesc="Decode and modify protobuf messages without their type definition"
arch=('any')
url="https://github.com/nccgroup/blackboxprotobuf"
license=('MIT')
depends=('python' 'python-six')
makedepends=('python-build' 'python-installer' 'python-poetry-core' 'python-wheel')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('87bf0d5d182fae1fb9dbb4570e214072558fbfe164e02e89cabbe7892d93c7a9')

build() {
  cd "blackboxprotobuf-${pkgver}/lib"
  python -m build --wheel --no-isolation
}

package() {
  cd "blackboxprotobuf-${pkgver}/lib"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 README.md CLI.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 ../LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
