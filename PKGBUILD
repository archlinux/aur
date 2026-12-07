# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=httptap-py
pkgver=0.9.0
pkgrel=1
pkgdesc="Break HTTP requests into DNS, connect, TLS, wait and transfer phases with waterfall timelines"
arch=('any')
url="https://github.com/ozeranskii/httptap"
license=('Apache-2.0')
depends=('python' 'python-argcomplete' 'python-cryptography' 'python-httpcore' 'python-httpx' 'python-rich')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-uv-build')
conflicts=('httptap-bin')
source=("https://files.pythonhosted.org/packages/source/h/httptap/httptap-${pkgver}.tar.gz")
sha256sums=('bec60f3c1b3b70de33901b6617e0c8d172d5ec386740a92ca123e63b81fba656')

build() {
  cd "httptap-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "httptap-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
