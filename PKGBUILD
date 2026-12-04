# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=crossplane-gixy
_projectname=crossplane
pkgver=0.5.17
pkgrel=1
pkgdesc="Reliable and fast NGINX configuration file parser"
arch=(any)
url="https://github.com/dvershinin/crossplane"
license=(Apache-2.0)
depends=(python)
optdepends=('python-simplejson: faster JSON encoding/decoding')
makedepends=(python-build python-installer python-setuptools)
checkdepends=(python-pytest)
provides=(crossplane)
conflicts=(crossplane)
options=(!debug)

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/dvershinin/$_projectname/archive/refs/tags/v$pkgver.tar.gz")
sha512sums=('a4178d0070eadfcc4ef46bf1ad7b5a80045038bcc7772d8c07eaf02c252e5f1938ce4abaf120a9485df8f22f1a90f97c7790893fad9de85962bbbffa05879153')
b2sums=('d9b3c11758303b09ce8003136f647c1275fe36dd48d48a7c1cce5c07c4dc7f4a3e660168fc5f31ffd48eb57428988277db4c01fd727ac8806c02e3b6f5cdda38')

build() {
  cd "$srcdir/$_projectname-$pkgver" || exit
  python -m build --wheel --no-isolation
}

check() {
  cd "$srcdir/$_projectname-$pkgver" || exit
  python -m pytest
}

package() {
  cd "$srcdir/$_projectname-$pkgver" || exit
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 AUTHORS.rst README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
}
