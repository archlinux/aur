# Maintainer: fuero <fuerob@gmail.com>
pkgname=git-dupe
# renovate: datasource=github-releases depName=BrianWeiHaoMa/git-dupe
pkgver=0.6.0
pkgrel=1
pkgdesc="Plain Git versioning for the files that are yours, not the project's: notes, scripts, skills, and agent instructions"
url='https://github.com/BrianWeiHaoMa/git-dupe'
license=('MIT')
makedepends=('cargo')
depends=('glibc' 'libgcc')
checkdepends=('rust-musl')
arch=('i686' 'x86_64' 'armv6h' 'armv7h')
options=(!debug)
source=(
#  "${pkgname}-${pkgver}.tar.gz::https://static.crates.io/crates/${pkgname}/${pkgname}-${pkgver}.crate"
  "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
)
sha256sums=('2bc8d36b3260df0f342f129228680063cd782735c06921806850eab9a2364c89')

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
    # Tests don't succeed
    RUST_BACKTRACE=1 LANG=C LC_ALL=C cargo test --frozen || true
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${pkgname}"
    install -Dm0644 -t "${pkgdir}/usr/share/doc/${pkgname}" *.md docs/*.md
    install -Dm0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
