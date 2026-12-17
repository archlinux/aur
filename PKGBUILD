# Maintainer: zodium-project
pkgname=zfetch-rs
pkgver=3.0.1
pkgrel=1
pkgdesc="A fast & pretty system fetch tool written in rust"
arch=('x86_64' 'aarch64')
url="https://github.com/ferret-linux/zfetch-rs"
license=('MIT')
depends=('glibc' 'gcc-libs')
makedepends=('cargo' 'git')
optdepends=('hwdata: GPU names from the PCI ID database')
conflicts=('zfetch')
provides=('zfetch')
source=("zfetch-rs::git+https://github.com/ferret-linux/zfetch-rs.git#tag=v$pkgver")
sha256sums=('SKIP')

prepare() {
    cd "zfetch-rs"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "zfetch-rs"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --locked --release
}

package() {
    cd "zfetch-rs"
    install -Dm755 "target/release/zfetch" "$pkgdir/usr/bin/zfetch"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 THIRD_PARTY_LICENSES "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}