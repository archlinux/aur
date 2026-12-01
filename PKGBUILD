# Maintainer: Charles Dong <chardon_cs@proton.me>

pkgname=python-unicode-rbnf
pkgver=2.5.2
pkgrel=1
epoch=
pkgdesc="A pure Python implementation of ICU's rule-based number format engine"
arch=('any')
url="https://github.com/rhasspy/unicode-rbnf"
license=('MIT')
groups=()
depends=(python)
makedepends=(
    git
    python-pytest
    python-installer
    python-setuptools
    python-wheel
)
checkdepends=()
optdepends=()
provides=()
conflicts=()
replaces=()
backup=()
options=()
install=
changelog=
source=("$pkgname-$pkgver::git+${url}.git#tag=v$pkgver")
noextract=()
sha256sums=('024a00dc9dd751d17423d9e91f8647702124ad802cd92b5cfc77a7ff8167ceec')
validpgpkeys=()

build() {
	cd "$pkgname-$pkgver"

    python -m build --wheel --no-isolation
}

check() {
	cd "$pkgname-$pkgver"

    PYTHONPATH="$PWD:$PYTHONPATH" pytest
}

package() {
	cd "$pkgname-$pkgver"

    python -m installer --destdir="$pkgdir" dist/*.whl

    install -vDm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE.md
}
