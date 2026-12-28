pkgname=iroh
pkgver=1.7.0
pkgrel=1
pkgdesc='Relay and DNS servers for iroh, p2p QUIC connections dialed by public key'
arch=(x86_64 aarch64)
url='https://github.com/n0-computer/iroh'
license=('MIT OR Apache-2.0')
depends=(glibc libgcc_s.so)
makedepends=(cargo)
provides=("iroh-relay=$pkgver" "iroh-dns-server=$pkgver")
conflicts=(iroh-relay iroh-dns-server)
options=(!lto)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('6a9267d7030208e2dcd23d37a78056108143dee1178c54588a04528668136a9544a0a959a2ec7b9f0612808fcadf2eda80dd103ca04b8b95dfeb1aeb63917355')

prepare() {
    cd "$pkgname-$pkgver"

    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's|host: ||p')"
}

build() {
    cd "$pkgname-$pkgver"

    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release \
        -p iroh-relay -p iroh-dns-server \
        --features iroh-relay/server \
        --bin iroh-relay --bin iroh-dns-server
}

package() {
    cd "$pkgname-$pkgver"

    install -Dm0755 -t "$pkgdir/usr/bin/" target/release/iroh-relay target/release/iroh-dns-server
    install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE-MIT
}
