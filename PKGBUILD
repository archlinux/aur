# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-cotengrust
pkgver=0.2.1
pkgrel=1
pkgdesc='Rust contraction ordering algorithms for tensor networks'
arch=(x86_64)
url=https://github.com/jcmgray/cotengrust
license=(AGPL-3.0-only)
depends=(python glibc libgcc)
makedepends=(rust python-maturin python-installer)
checkdepends=(python-pytest)
options=(!lto)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('9f22e4f9b919e6c19a4da2d351ae8253c63c3fc63dd7fe9e2e97ad76b49d726a')

prepare() {
  cd "cotengrust-$pkgver"
  cargo fetch --locked
}

build() {
  cd "cotengrust-$pkgver"
  maturin build --locked --offline --release --interpreter python
}

check() {
  python -m venv --system-site-packages --without-pip check-env
  check-env/bin/python -m installer "cotengrust-$pkgver"/target/wheels/*.whl
  check-env/bin/python -I -m pytest -ra "cotengrust-$pkgver/tests"
}

package() {
  cd "cotengrust-$pkgver"
  python -m installer --destdir="$pkgdir" target/wheels/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
