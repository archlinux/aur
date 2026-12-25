# Maintainer: Anakojm <https://anakojm.net/about.html>

pkgname="aoc-cli-git"
pkgver="r111.8192ad5"
pkgrel=2
pkgdesc="Advent of Code command-line tool"
arch=('x86_64' 'aarch64')
url="https://github.com/scarvalhojr/${pkgname%-git}"
license=('MIT')
depends=('libgcc' 'openssl-3' 'glibc')
makedepends=('git' 'cargo')
source=("$pkgname::git+$url")
md5sums=('SKIP')

pkgver(){
        cd "$pkgname"
        printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare(){
        cd "$pkgname"
        export RUSTUP_TOOLCHAIN=stable
        cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build(){
        cd "$pkgname"
        export RUSTUP_TOOLCHAIN=stable
        export CARGO_TARGET_DIR=target
        # the locked openssl-sys does not support OpenSSL 4
        export PKG_CONFIG_PATH=/usr/lib/openssl-3/pkgconfig
        cargo build --frozen --release --all-features
}

check(){
        cd "$pkgname"
        export RUSTUP_TOOLCHAIN=stable
        export PKG_CONFIG_PATH=/usr/lib/openssl-3/pkgconfig
        cargo test --frozen --all-features
}

package(){
        cd "$pkgname"
        install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/${pkgname%-cli-git}"
        install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE
}
