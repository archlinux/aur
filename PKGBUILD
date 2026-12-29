# Maintainer: TheBill2001 <tuantran1632001 at gmail dot com>

_pkgname=libloot
pkgname="python-${_pkgname}"
pkgver=0.29.9
pkgrel=1
pkgdesc="An experimental Python wrapper around ${_pkgname}"
arch=('any')
url="https://loot.github.io"
license=('GPL-3.0-only')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/loot/${_pkgname}/archive/refs/tags/${pkgver}.tar.gz")
depends=('python>=3.8')
makedepends=('cargo' 'maturin>=1.8' 'maturin<2.0' 'python-installer')
sha256sums=('3a3bdb6fb1b770e1d2344f013842cebbd1971c87328627421ce8b23ebdb1e36b')

prepare() {
    cd "${_pkgname}-${pkgver}/python"

    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "${_pkgname}-${pkgver}/python"

    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    maturin build --locked --release --all-features --target "$(rustc --print host-tuple)" --strip --compatibility linux
}

package() {
    cd "${_pkgname}-${pkgver}/python"

    install -Dm0644 ../LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    python -m installer -d "$pkgdir" target/wheels/libloot-"$pkgver"*.whl

    find "$pkgdir" -type f -name "*.cyclonedx.json" -exec sed -i "s|$srcdir|/build|g" {} +
}
