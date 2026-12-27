# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Chih-Hsuan Yen <yan12125@archlinux.org>

pkgname=python-evalidate
pkgver=2.2.0
pkgrel=1
pkgdesc='Safe and fast evaluation of untrusted user-supplied Python expressions'
arch=(any)
url='https://github.com/yaroslaff/evalidate'
license=(MIT)
depends=(python python-faker)
makedepends=(git python-build python-installer python-hatchling python-wheel)
checkdepends=(python-pytest)
source=("$pkgname::git+$url#tag=v$pkgver")
sha256sums=('6f2ca3c9e01305624842783396783c32172148e0a8ddeda433dca1491c8d3e33')

build() {
    cd "$pkgname"
    python -m build --wheel --no-isolation
}

check() {
    cd "$pkgname"
    pytest tests -k 'not test_parser_errors_wrapped'
}

package() {
    cd "$pkgname"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname
}
