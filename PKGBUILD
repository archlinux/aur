# Maintainer: sitiyou <sitiyou7@gmail.com>

pkgname=python-kara-templater
pkgver=2.6.0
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
sha256sums=('0c57b12b74c2840de6749ea278ae2fe65eba459d93aa21f2d69d686094c1742d')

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
