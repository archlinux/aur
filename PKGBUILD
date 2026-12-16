# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=skills-cli
_pkgname=skill
pkgver=0.8.3
pkgrel=1
pkgdesc='Blazing-fast Vercel Skills CLI, reborn in Rust'
arch=('x86_64')
url='https://github.com/qntx-labs/skill'
license=('MIT OR Apache-2.0')
depends=('gcc-libs' 'glibc' 'git')
makedepends=('cargo')
optdepends=('github-cli: use gh authentication token for GitHub API requests')
source=("$_pkgname-$pkgver.tar.gz::https://github.com/qntx-labs/skill/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('ac89f71e7eb9ba5a7fcdf3b79af22c3eb9c5e9f814ada043d1f52cea5081c826e3cd8582e285793adb59e26312c1ef34f78387b73435d3829e2330f53314195f')
options=('!lto')

prepare() {
    cd $_pkgname-$pkgver
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd $_pkgname-$pkgver
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p skills-cli

    local shell
    for shell in bash fish zsh; do
        target/release/skills completions $shell > completions.$shell
    done
}

package() {
    cd $_pkgname-$pkgver
    install -Dm755 target/release/skills -t "$pkgdir/usr/bin"
    install -Dm644 completions.bash "$pkgdir/usr/share/bash-completion/completions/skills"
    install -Dm644 completions.fish "$pkgdir/usr/share/fish/vendor_completions.d/skills.fish"
    install -Dm644 completions.zsh "$pkgdir/usr/share/zsh/site-functions/_skills"
    install -Dm644 LICENSE-MIT -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
