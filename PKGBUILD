# Maintainer: Eric Long <i@hack3r.moe>

pkgname=exabgp
pkgver=5.0.15
pkgrel=1
pkgdesc="The BGP swiss army knife of networking"
url="https://github.com/Exa-Networks/exabgp"
license=('BSD-3-Clause')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
checkdepends=('python-hypothesis' 'python-psutil' 'python-pytest'
              'python-pytest-asyncio' 'python-pytest-benchmark' 'python-pytest-timeout')
arch=('any')
source=("exabgp-${pkgver}.tar.gz::https://github.com/Exa-Networks/exabgp/archive/${pkgver}.tar.gz"
        'examples-path.patch'
        'small-test-pipes.patch')
sha256sums=('7cea19051488a9f3a9f29322044e37a3049765f4f9483a9ab693e438df1d7666'
            '85461f471bf65138c7dd6aab7267231f8a929310a09dcb946fad5773d2c3d7a6'
            '87ef29d7ff454e666caad3b86790819b16b3db95a8c57d3de7f47b647e4abc75')

prepare() {
  cd "$srcdir/exabgp-$pkgver"

  # Wheel data paths are relative to /usr.
  patch -Np1 -F0 -i "$srcdir/examples-path.patch"

  # Avoid blocking writes when the build user's pipe capacity is limited.
  patch -Np1 -F0 -i "$srcdir/small-test-pipes.patch"
}

build() {
  cd "$srcdir/exabgp-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$srcdir/exabgp-$pkgver"
  exabgp_log_enable=false python -m pytest -q --benchmark-disable
}

package() {
  cd "$srcdir/exabgp-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -m 755 -d "${pkgdir}/usr/lib/systemd/system"
  install -m 644 etc/systemd/exabgp.service "${pkgdir}/usr/lib/systemd/system/exabgp.service"
  install -D -m644 LICENCE.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
