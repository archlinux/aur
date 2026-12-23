# Maintainer: Vitaliy VVS Star <vitaliy <dot> star <at> Gmail-DOT-Com>

pkgname=rkn-block-checker
pkgver=0.6.0
pkgrel=1
pkgdesc="Diagnose RKN/TSPU internet blocks layer by layer (DNS, TCP, TLS, HTTP)"
arch=('any')
url="https://github.com/MayersScott/rkn-block-checker"
license=('MIT')
depends=('python>=3.10' 'python-requests')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://github.com/MayersScott/rkn-block-checker/releases/download/v${pkgver}/rkn_block_checker-${pkgver}.tar.gz")
sha256sums=('22686d203fd7b32ab16b678496c1642472fe891bc8092f97bd3e36cf3a6b739c')
b2sums=('d189f2bcda62ca613ae5b23de9beb475fdc08cf3e21e1a16d9b2fceae329ab5d1c82ca9457fccdb14a346927baf9ab099ef31de7950f48582c56584d4341cdf0')

build() {
  cd "rkn_block_checker-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "rkn_block_checker-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
