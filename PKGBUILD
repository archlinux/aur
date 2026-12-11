# Maintainer: fuero <fuerob@gmail.com>
pkgname=tablecli
# renovate: datasource=github-releases depName=tablecli/tablecli
pkgver=0.3.1
pkgrel=1
pkgdesc='Fast, portable terminal UI for browsing databases'
url='https://github.com/tablecli/tablecli'
license=('Apache-2.0' 'MIT')
makedepends=('cargo' 'clang')
depends=('glibc' 'libgcc' 'unixodbc')
options=('!lto')
arch=('i686' 'x86_64' 'armv6h' 'armv7h')
source=(
  #"${pkgname}-${pkgver}.tar.gz::https://static.crates.io/crates/${pkgname}/${pkgname}-${pkgver}.crate"
  "${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/source.tar.gz"
)
sha256sums=('5941eef32976fd8ec6c4c96d993d39a45ee8b1e48f0c8a540f4fccfc4dacf0aa')

prepare() {
    export RUSTUP_TOOLCHAIN=stable
    cd "${pkgname}-${pkgver}"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cd "${pkgname}-${pkgver}"
    cargo build --frozen --release
}

check() {
    export RUSTUP_TOOLCHAIN=stable
    cd "${pkgname}-${pkgver}"
    RUST_BACKTRACE=1 LANG=C LC_ALL=C cargo test --frozen || true
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${pkgname}"
    install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${pkgname}-duckdb"
    install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${pkgname}-mongodb"
    install -Dm644  -t "${pkgdir}/usr/share/doc/${pkgname}" *.md docs/*.md
    install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
    install -Dm644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
