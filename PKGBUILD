# Maintainer: rozeraf <136557397+rozeraf@users.noreply.github.com>

pkgname=elx
pkgver=0.4.0
pkgrel=1
pkgdesc='Fast, configurable ls replacement with git status, tree view and gitignore-aware filtering'
arch=('x86_64')
url='https://github.com/rozeraf/elx'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
checkdepends=('git')
optdepends=('ttf-nerd-fonts-symbols: file icons')
# The release profile has no debug info, so a -debug package would be empty.
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('d5379e96e528108b6c52baccb46ca4fbb2dcb7190eeeec5112d32f7072195a95b52c52a4e50647802e72604afddcb694f5ec4abbab78dec6c8904600c9916c8e')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc --print host-tuple)"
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
    export CARGO_TARGET_DIR=target
    cargo test --frozen
}

package() {
    cd "$pkgname-$pkgver"
    local bin=target/release/elx
    install -Dm755 "$bin" "$pkgdir/usr/bin/elx"
    "$bin" --man | install -Dm644 /dev/stdin "$pkgdir/usr/share/man/man1/elx.1"
    "$bin" --completions bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/elx"
    "$bin" --completions zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_elx"
    "$bin" --completions fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/elx.fish"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE THIRD-PARTY-LICENSES.html
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/" README.md
}
