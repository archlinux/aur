# Maintainer: agony <27015 at riseup dot net>

pkgname=lisette
pkgver=0.13.2
pkgrel=1
pkgdesc='Little language inspired by Rust that compiles to Go'
arch=('x86_64' 'aarch64')
url='https://github.com/ivov/lisette'
license=('MIT')
depends=('glibc' 'go' 'libgcc')
makedepends=('cargo')
optdepends=('git: create a repository in new projects')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/lisette-v${pkgver}.tar.gz")
sha256sums=('331ebfca7e27f00df831d364d5be2083570ed6cbb876942d7e9b1c92de145dcb')

prepare() {
  cd "lisette-lisette-v${pkgver}"
  sed -i 's|env!("CARGO_MANIFEST_DIR")|"/usr/share/lisette"|' crates/cli/src/fs.rs
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "lisette-lisette-v${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --package lisette
  for shell in bash fish zsh; do
    target/release/lis complete "${shell}" > "completion.${shell}"
  done
}

check() {
  cd "lisette-lisette-v${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export NO_COLOR=1
  cargo test --frozen --release --workspace --lib --bins -- --quiet
  cargo test --frozen --release --package tests \
    --test fast_suite --test fast_lsp --test fast_release -- --quiet
}

package() {
  cd "lisette-lisette-v${pkgver}"
  install -Dm755 target/release/lis -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/lis"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/lis.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_lis"
  install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
