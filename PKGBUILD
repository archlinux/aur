# Maintainer: Dory <dory@dory.moe>
_name=davey
pkgname=python-davey
pkgver=0.1.7
pkgrel=1
pkgdesc="A Discord Audio & Video End-to-End Encryption (DAVE) Protocol implementation"
arch=('x86_64' 'aarch64')
url="https://github.com/Snazzah/davey"
license=('MIT')
depends=('glibc' 'libgcc' 'python')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-maturin' 'cargo')
options=('!lto')
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/Snazzah/davey/refs/tags/py-$pkgver/LICENSE")
sha256sums=('0dac68c6baa1cbfd1048b87526d29c9184feb7d8175f5dc241df348c4307a8c0'
            '90760006b6e6c76a67476de39bee25e42e584679eac5d608765355d5d54e8afa')

build() {
  cd "$srcdir/$_name-$pkgver"
  export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"
  export CARGO_TARGET_DIR=target
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 "$srcdir/LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
