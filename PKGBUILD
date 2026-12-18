# Maintainer: agony <27015 at riseup dot net>

pkgname=fallow
pkgver=3.59.0
pkgrel=1
pkgdesc='Codebase intelligence for TypeScript and JavaScript'
arch=('x86_64' 'aarch64')
url='https://github.com/fallow-rs/fallow'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
install=fallow.install
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('e073357e5fadecd8616f3605450f50a7cff79ea93714850c3117bcbf97d685f0')

prepare() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
  cargo fetch --locked --target host-tuple --manifest-path tools/similar-code-sidecar/Cargo.toml
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS+=" --remap-path-prefix=${srcdir}=/"
  export CFLAGS+=" -ffile-prefix-map=${srcdir}=/"
  cargo build --frozen --release -p fallow-cli -p fallow-lsp -p fallow-mcp --bin fallow --bin fallow-lsp --bin fallow-mcp
  cargo build --frozen --release --manifest-path tools/similar-code-sidecar/Cargo.toml
}

check() {
  cd "${pkgname}-${pkgver}"
  [[ "$(target/release/fallow --version)" == "fallow ${pkgver}" ]]
  [[ "$(target/release/fallow-lsp --version)" == "fallow-lsp ${pkgver}" ]]
  [[ "$(target/release/fallow-mcp --version)" == "fallow-mcp ${pkgver}" ]]
  [[ "$(target/release/fallow-similar-code --version)" == "fallow-similar-code ${pkgver}" ]]
  [[ "$(target/release/fallow list --entry-points --no-cache --quiet -r tests/fixtures/basic-project)" == 'src/index.ts (package.json main)' ]]
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 target/release/fallow target/release/fallow-lsp target/release/fallow-mcp target/release/fallow-similar-code -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 tools/similar-code-sidecar/LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/tools/similar-code-sidecar"
}
