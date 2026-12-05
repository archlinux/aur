# Maintainer: Evan Chen <evan@evanchen.cc>

pkgname=axiom-axle
_name=axiom_axle
pkgver=1.10.0
pkgrel=1
pkgdesc='Lean evaluation and metaprogramming utilities for provers'
arch=(any)
url=https://github.com/AxiomMath/axiom-lean-engine
license=(MIT)
depends=(python python-aiohttp python-requests python-tenacity)
makedepends=('python-build' 'python-installer' 'python-setuptools')
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz"
  LICENSE)
b2sums=('2be1efe33732d30f92f9853c06a2d72818c146f575bd800b4235ef8b66d1d09a46ff25551950621bf3c2f0a2d928e71432ed3082c0cdb2e399765ab0d436c1e0'
        'e9ec8a1968105008f490a9cf41adda1e809c1699eb1dd41a8a5c9b5a1d93bf0ba296104ac1c296c481facf33e8b4e87b7f24bfd90e5dbf65140f686837b34359')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
