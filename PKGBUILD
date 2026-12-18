# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=servonaut
pkgver=2.37.1
pkgrel=1
pkgdesc="Manage AWS, Hetzner, OVH and custom servers from one TUI"
arch=('any')
url="https://github.com/zb-ss/servonaut"
license=('MIT')
depends=('python' 'python-bcrypt' 'python-boto3' 'python-cryptography' 'python-httpx' 'python-httpx-sse' 'python-keyring' 'python-pynacl' 'python-regex' 'python-tabulate' 'python-textual')
optdepends=(
  'python-numpy: voice input'
  'python-requests: headless account sign-in'
  'python-gobject: desktop launcher'
)
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
source=("https://files.pythonhosted.org/packages/source/s/servonaut/servonaut-${pkgver}.tar.gz")
sha256sums=('b307b8a6304b18f44327e93c5e2f19bba5c2fef511e11adf5b773af245a7598c')

build() {
  cd "servonaut-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "servonaut-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
