# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=logmerger
pkgver=0.14.0
pkgrel=1
pkgdesc="View multiple log files on one merged timeline"
arch=('any')
url="https://github.com/ptmcg/logmerger"
license=('MIT')
depends=('python' 'python-littletable' 'python-rich' 'python-textual' 'python-typing_extensions')
optdepends=(
  'python-orjson: faster parsing of JSON log lines'
)
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
source=("https://files.pythonhosted.org/packages/source/l/logmerger/logmerger-${pkgver}.tar.gz")
sha256sums=('e6b77e4c31aa02b50d81dfc61559d4b27fb0343db059035d31255ef4bc4dd836')

build() {
  cd "logmerger-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "logmerger-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
