# Maintainer: Moins Technologies Inc. <https://github.com/Moins-Technologies-Inc>

pkgname=ouro-cli
pkgver=0.1.0
pkgrel=1
pkgdesc="Command-line interface for Ouro desktop configuration, theme, render, GPU, and IPC tooling"
arch=('x86_64')
url="https://github.com/Moins-Technologies-Inc/OuroCLI"
license=('LicenseRef-FCL-1.0')
depends=('gcc-libs' 'glibc')
makedepends=('cargo' 'clang' 'mold')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Moins-Technologies-Inc/OuroCLI/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('1cfe2896bf6c536e541545a89ca77167d921938b3c601f6b8da18297f1fd860ec3f75f00c6514805d591196057d1c6066aa5e90a24cf48afe3df245a82377ebf')
options=('!lto' '!debug')

# The source tree pins Rust 1.100.0 (rust-toolchain.toml) and links with
# clang + mold (.cargo/config.toml). RUSTUP_TOOLCHAIN is unset so the pin applies.

prepare() {
  unset RUSTUP_TOOLCHAIN
  cd "OuroCLI-${pkgver}"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  unset RUSTUP_TOOLCHAIN
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=${srcdir}=/usr/src/debug/${pkgname} --remap-path-prefix=${CARGO_HOME:-$HOME/.cargo}=/usr/src/cargo"
  cd "OuroCLI-${pkgver}"
  cargo build --frozen --release --bin ouro
  mkdir -p target/completions
  ./target/release/ouro completions bash > target/completions/ouro.bash
  ./target/release/ouro completions fish > target/completions/ouro.fish
  ./target/release/ouro completions zsh  > target/completions/_ouro
}

check() {
  unset RUSTUP_TOOLCHAIN
  export CARGO_TARGET_DIR=target
  cd "OuroCLI-${pkgver}"
  cargo test --frozen --locked
}

package() {
  cd "OuroCLI-${pkgver}"
  install -Dm755 target/release/ouro -t "${pkgdir}/usr/bin"
  install -Dm644 target/completions/ouro.bash \
    "${pkgdir}/usr/share/bash-completion/completions/ouro"
  install -Dm644 target/completions/ouro.fish \
    "${pkgdir}/usr/share/fish/vendor_completions.d/ouro.fish"
  install -Dm644 target/completions/_ouro \
    "${pkgdir}/usr/share/zsh/site-functions/_ouro"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
