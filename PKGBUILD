# Maintainer: sitiyou <sitiyou7@gmail.com>

pkgname=python-kara-templater
pkgver=2.4.0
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
sha256sums=('f052f30e487d9800aefe88f798d2c06e5ad4e7f5140b5c26c7ea0839f4d0839a'
            'dc6c0258503fd715c2414ff07611c1596e97866aa581d8771c2b32f344c4a009')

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
