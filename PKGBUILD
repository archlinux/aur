# Maintainer: Benny <zuiden@ilorentz.org>
pkgname=foxguard
pkgver=0.14.3
pkgrel=1
pkgdesc='Security scanner as fast as a linter. 200+ built-in rules, 12 languages, sub-second scans'
arch=('x86_64')
url='https://github.com/0sec-labs/0security/tree/main/crates/foxguard'
license=('MIT OR Apache-2.0')
depends=('gcc-libs')
makedepends=('cargo' 'git')
options=('!lto')
# foxguard is developed inside the 0security monorepo (crates/foxguard).
# Release tags there are 0security versions; the foxguard version is read
# from the crate manifest of the latest tag.
_srcname=0security
source=("$_srcname::git+https://github.com/0sec-labs/0security.git")
sha256sums=('SKIP')

_latest_tag() {
    git tag --list 'v[0-9]*' --sort=-v:refname | head -n1
}

pkgver() {
    cd "$_srcname"
    git show "$(_latest_tag):crates/foxguard/Cargo.toml" \
        | sed -n 's/^version *= *"\(.*\)"/\1/p' | head -n1
}

prepare() {
    cd "$_srcname"
    git checkout --quiet --detach "$(_latest_tag)"

    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$_srcname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p foxguard
}

check() {
    cd "$_srcname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --release -p foxguard
}

package() {
    cd "$_srcname"
    install -Dm755 target/release/foxguard              "$pkgdir/usr/bin/foxguard"
    install -Dm755 target/release/foxguard-mcp          "$pkgdir/usr/bin/foxguard-mcp"
    install -Dm755 target/release/foxguard-adapter      "$pkgdir/usr/bin/foxguard-adapter"
    install -Dm644 crates/foxguard/LICENSE-MIT          "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
    install -Dm644 crates/foxguard/LICENSE-APACHE       "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
    install -Dm644 crates/foxguard/README.md            "$pkgdir/usr/share/doc/$pkgname/README.md"
}
