# Maintainer: sitiyou <sitiyou7@gmail.com>

pkgname=python-kara-templater
pkgver=2.0.1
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
sha256sums=('f56e7492527a0602ca4cfd785e3df47dbaa807ecc61606efb31ce67201f4b154'
            '83a539552692a075eaf7574d6ea819083a12948c7ad0e0f2988e8874e4fb71f7')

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
