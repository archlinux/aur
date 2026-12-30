# Maintainer: lingsamuel <lingsamuelgrace at gmail dot com>
pkgname=zsh-segment
pkgver=0.1.0
pkgrel=1
pkgdesc='Chinese word movement and deletion for Zsh, powered by jieba-rs'
arch=('x86_64' 'aarch64')
url='https://github.com/lingsamuel/zsh-segment'
license=('MIT')
_release="$url/releases/download/v$pkgver"
depends=('zsh' 'glibc' 'libgcc' 'zstd')
makedepends=('cargo')
source=("$_release/$pkgname-$pkgver-src.tar.gz")
sha256sums=('73fd3193ff5d2975adf9982063efbfd2d1925a1d425dff93830e36918d4fd2ac')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    # Use Arch's libzstd. GCC's slim LTO objects cannot be linked by rust-lld.
    RUSTUP_TOOLCHAIN=stable ZSTD_SYS_USE_PKG_CONFIG=1 CARGO_NET_OFFLINE=true make build
}

check() {
    cd "$pkgname-$pkgver"
    RUSTUP_TOOLCHAIN=stable ZSTD_SYS_USE_PKG_CONFIG=1 cargo test --release --frozen
}

package() {
    cd "$srcdir/zsh-segment-$pkgver"
    local plugin="$pkgdir/usr/share/zsh/plugins/zsh-segment"
    install -Dm644 zsh-segment.plugin.zsh -t "$plugin"
    install -Dm644 zsh/*.zsh -t "$plugin/zsh"
    install -Dm755 bin/zsh-segment -t "$pkgdir/usr/lib/zsh-segment"
    ln -sr "$pkgdir/usr/lib/zsh-segment" "$plugin/bin"
    install -Dm644 LICENSE licenses/*.txt -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 manual/installation.md -t "$pkgdir/usr/share/doc/$pkgname"
}
