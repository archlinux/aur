# Maintainer: Jochem Kuipers <jochem@kuipers.cc>

pkgname=rpcstools
pkgver=0.1.3
pkgrel=1
pkgdesc='Download and install official PS3 game updates for RPCS3'
arch=('x86_64')
url='https://github.com/JochemKuipers/rpcstools'
license=('MIT')
depends=('gcc-libs' 'glibc' 'openssl')
makedepends=('cargo')
optdepends=('rpcs3: install downloaded game updates')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('2c5016e07349b9d74df711e37e4f6d5b66e06172666fb1dd538134941dc3c762')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
