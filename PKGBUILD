# Maintainer: Dashie Kattunge
pkgname=neo-lolcat
pkgver=0.1.0 # replace with the version listed on lib.rs/crates/neo-lolcat
pkgrel=1
pkgdesc="A Rust implementation of lolcat"
url='https://lib.rs/crates/neo-lolcat' # replace with upstream Git repo if preferred
arch=('x86_64')
license=('MIT') # verify license on the crate page (e.g. MIT, Apache-2.0)
provides=('lolcat')
conflicts=('lolcat')
depends=('glibc' 'gcc-libs')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('36060e1f1f7977133c3cd88571f5d05dc08235095e1bce1d9fe7b474c14dec32')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "target/release/lolcat" -t "$pkgdir/usr/bin"
    if [ -f LICENSE ]; then
        install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
    elif [ -f LICENSE-MIT ]; then
        install -Dm644 LICENSE-MIT -t "$pkgdir/usr/share/licenses/$pkgname"
    fi
}
