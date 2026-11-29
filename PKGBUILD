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
    # One file per command (makepkg stops on a failing one, which it does not in a pipe), each
    # checked for content, so an empty man page or completion file is never packaged.
    mkdir -p generated
    target/release/elx --man > generated/elx.1
    target/release/elx --completions bash > generated/elx.bash
    target/release/elx --completions zsh > generated/_elx
    target/release/elx --completions fish > generated/elx.fish
    local file
    for file in generated/*; do
        [[ -s $file ]] || { echo "empty: $file" >&2; return 1; }
    done
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/elx "$pkgdir/usr/bin/elx"
    install -Dm644 generated/elx.1 "$pkgdir/usr/share/man/man1/elx.1"
    install -Dm644 generated/elx.bash "$pkgdir/usr/share/bash-completion/completions/elx"
    install -Dm644 generated/_elx "$pkgdir/usr/share/zsh/site-functions/_elx"
    install -Dm644 generated/elx.fish "$pkgdir/usr/share/fish/vendor_completions.d/elx.fish"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE THIRD-PARTY-LICENSES.html
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/" README.md
}
