# Maintainer: sitiyou <sitiyou7@gmail.com>

pkgname=python-kara-templater
pkgver=2.4.1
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
source=("https://files.pythonhosted.org/packages/source/k/kara-templater/kara_templater-$pkgver.tar.gz")
sha256sums=('0e265b7a4268c22ef332e8d32e761f2ad2aac65df5ab411a40215be29f04a7d5')

prepare() {
  cd "kara_templater-$pkgver"
  cargo fetch --locked --manifest-path native/core/Cargo.toml
}

build() {
  cd "kara_templater-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "kara_templater-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
