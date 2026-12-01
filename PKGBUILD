# Maintainer: sitiyou <sitiyou7@gmail.com>

pkgname=python-kara-templater
pkgver=2.0.0
pkgrel=1
pkgdesc='Python karaoke engine compiling declarative scenes into libplacebo Hooks'
arch=('x86_64')
url='https://github.com/sitiyou/python-kara-templater'
license=('MIT')
depends=(
  'python>=3.12'
  'python-orjson>=3.11'
  'python-orjson<4'
  'glibc'
  'libgcc'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools>=77'
  'cargo'
  'rust-wasm'
)
checkdepends=(
  'python-pytest'
  'python-fonttools'
  'nodejs'
  'ttf-dejavu'
  'noto-fonts-cjk'
)
source=("https://files.pythonhosted.org/packages/source/k/kara-templater/kara_templater-$pkgver.tar.gz"
        "check-core.sh")
sha256sums=('feeb5f11687e08aa1a0fe8f271a035564aad44bc19a70bd9983e5260169ece4f'
            '34a8526e90cb931061fb4df741b7e9738f9d5d8c9900dd5ba34c29b4ca82cb68')

prepare() {
  cd "kara_templater-$pkgver"
  cargo fetch --locked --manifest-path native/core/Cargo.toml
}

build() {
  cd "kara_templater-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$(mktemp -d "$srcdir/check.XXXXXXXX")"
  bash "$srcdir/check-core.sh" "$srcdir/kara_templater-$pkgver"
}

package() {
  cd "kara_templater-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
