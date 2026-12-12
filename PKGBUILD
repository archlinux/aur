# Maintainer: Matthew Sexton <matthew@asylumtech.com>

pkgname=skills-manager-tui
pkgver=0.1.4
pkgrel=1
pkgdesc='Terminal manager for Agent Skills shared between coding agents'
url='https://github.com/yaojie-shen/Skills-Manager-TUI'
license=('MIT')
makedepends=('cargo')
checkdepends=('git')
depends=('glibc' 'libgcc')
optdepends=(
    'git: git-backed skill imports and root backup'
    'curl: archive URL skill imports'
)
arch=('x86_64' 'aarch64')

source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
source+=("LICENSE")
b2sums=('dad89451d4f5a2cef73a17f158a8cc23c6685bb0fa0ba954b904cb9c1fb84d9986159a4117e4b95ab440b5d41ccef53f91f5057dc831a4f3d6a8c5431a92787e'
        '5c48f266d59914d403b301127c3adc2ef394a21135f845dec546217aaa77d13333798327af9fae715ce035d36874270e4d822ddec1d8d145eef1800f5c096fea')

prepare() {
    cd "Skills-Manager-TUI-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd "Skills-Manager-TUI-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
}

check() {
    cd "Skills-Manager-TUI-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --all-features
}

package() {
    cd "Skills-Manager-TUI-$pkgver"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/skills"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}

