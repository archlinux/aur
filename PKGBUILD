# Maintainer: yuhldr <yuhldr@qq.com>

pkgname=('phonors')
pkgver=0.10.0
pkgrel=1
pkgdesc="A Python module implemented in Rust for Phonopy"
arch=('x86_64')
url="https://github.com/phonopy/phonors"
license=('BSD-3-Clause')
provides=('python-phonors')
depends=(
    "python"
)
makedepends=(
    'maturin'
    'python-installer'
    git
    'rust'
)


source=("git+https://github.com/phonopy/phonors.git#tag=v${pkgver}")
sha256sums=('SKIP')


# 调优开关：设为 1 启用 target-cpu=native
_use_native_opt=0

build() {
    cd "$srcdir"/"$pkgname"
    rm -rf target/wheels/

    if [[ $_use_native_opt -eq 1 ]]; then
        export RUSTFLAGS='-C target-cpu=native'
    fi

    maturin build --release --locked --strip --compatibility linux
}


package() {
  cd "$srcdir"/"$pkgname"
  python -m installer --destdir="$pkgdir" target/wheels/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
