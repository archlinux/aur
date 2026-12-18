# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=telert
pkgver=0.3.2
pkgrel=1
pkgdesc="Alerts when commands finish, code runs or system events happen"
arch=('any')
url="https://github.com/navig-me/telert"
license=('MIT')
depends=('python' 'python-beautifulsoup4' 'python-ping3' 'python-psutil' 'python-requests')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
source=("https://files.pythonhosted.org/packages/source/t/telert/telert-${pkgver}.tar.gz")
sha256sums=('03e485f46580eab478c45244b7830d552b7a02d256e75927800d0bb32b2a44ff')

build() {
  cd "telert-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "telert-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
