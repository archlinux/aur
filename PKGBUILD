# Maintainer: futpib

pkgname=pigeons-git
pkgver=0.2.6.r2.ga27d99e
pkgrel=1
pkgdesc='Peer-to-peer SSH tunnels over Iroh without a public IP or port forwarding'
arch=('x86_64' 'aarch64')
url='https://github.com/n0-computer/pigeons'
license=('MIT OR Apache-2.0')
depends=('ca-certificates' 'glibc' 'libgcc' 'openssh')
makedepends=('cargo' 'git')
provides=("pigeons=$pkgver")
conflicts=('pigeons')
source=("pigeons::git+$url.git#branch=main")
sha256sums=('SKIP')

export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target

pkgver() {
    cd "$srcdir/pigeons" || return
    git describe --tags --long --match 'v[0-9]*' |
        sed -E 's/^v//; s/-([0-9]+)-g([0-9a-f]+)$/.r\1.g\2/; s/-/./g'
}

prepare() {
    cd "$srcdir/pigeons" || return
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
    cd "$srcdir/pigeons" || return
    CFLAGS+=' -ffat-lto-objects'
    CXXFLAGS+=' -ffat-lto-objects'
    cargo build --frozen --release --bin pigeons
}

check() {
    cd "$srcdir/pigeons" || return
    cargo test --frozen --release
}

package() {
    cd "$srcdir/pigeons" || return
    install -Dm755 target/release/pigeons "$pkgdir/usr/bin/pigeons"
    install -Dm644 README.md "$pkgdir/usr/share/doc/pigeons/README.md"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE
}
