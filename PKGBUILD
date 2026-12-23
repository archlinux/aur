# Maintainer: Martin Stark <m@ayu.im>
pkgname=nvoc-cli
pkgver=0.4.0
pkgrel=1
pkgdesc="NVIDIA Blackwell GPU overclocking utility for Linux"
arch=('x86_64')
url="https://github.com/martinstark/nvoc"
license=('MIT')
depends=('gcc-libs')
optdepends=('nvidia-utils: required for GPU communication via NVML')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('e2eb7b3875148876cb0746b29e3953142eac129aa96ab6397fc2ab08daeeae29')

prepare() {
    cd "nvoc-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "nvoc-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
}

check() {
    cd "nvoc-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --all-features
}

package() {
    cd "nvoc-$pkgver"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/nvoc"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 docs/rm-xbar-direct.md "$pkgdir/usr/share/doc/$pkgname/docs/rm-xbar-direct.md"
    install -Dm644 src/nvml/NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE-nvml"
    install -Dm644 src/rm/NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE-rm"
}
