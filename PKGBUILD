# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Chih-Hsuan Yen <yan12125@archlinux.org>

pkgname=python-evalidate
pkgver=2.2.1
pkgrel=1
pkgdesc='Safe and fast evaluation of untrusted user-supplied Python expressions'
arch=(any)
url='https://github.com/yaroslaff/evalidate'
license=(MIT)
depends=(python python-faker)
makedepends=(git python-build python-installer python-hatchling python-wheel)
checkdepends=(python-pytest)
source=("$pkgname::git+$url#tag=v$pkgver")
sha256sums=('8c2fea9282a6a2382f4b68219dda30e821ef0a290bcd2d3e0948325977074c44')

build() {
    cd "$pkgname"
    python -m build --wheel --no-isolation
}

check() {
    cd "$pkgname"
    pytest tests -x
}

package() {
    cd "$pkgname"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname
}
