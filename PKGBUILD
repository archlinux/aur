# Maintainer: Sean Snell <ssnell@lakecs.net>
pkgname=smc-bridge-hrdctl
pkgver=0.5.0
pkgrel=1
pkgdesc="smc-bridge plugin and CLI for Ham Radio Deluxe's native TCP IP Server"
arch=('any')
url="https://github.com/dhtseany/smc-bridge-hrdctl"
license=('GPL-3.0-or-later')
depends=('python')
optdepends=('smc-bridge: control HRD from the SMC-Mixer through the hrdctl plugin')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
source=("$pkgname-$pkgver.tar.gz::https://github.com/dhtseany/smc-bridge-hrdctl/archive/refs/tags/v$pkgver.tar.gz")
sha512sums=('37e875301c6dc31abf885b19f93c628ac3170fec668c6f08fe6ca01666ac78b440a3c969d2155b801a5ea287a7395fe0f2461015982b961839add81b2881d92b')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  python -m unittest discover -s tests -v
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
