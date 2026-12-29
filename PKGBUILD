# Maintainer: Luis Martinez <aur at lmartinez dot dev>

pkgname=apollo-rover
_pkg=rover
pkgver=1.1.0
pkgrel=2
pkgdesc="CLI for Apollo's suite of GraphQL developer productivity tools"
arch=(x86_64)
url='https://github.com/apollographql/rover'
license=(MIT)
depends=(libgcc libgcc_s.so libgit2 libgit2.so)
makedepends=(cargo git)
replaces=(apollo-rover-fed2)
options=(!lto)
install=rover.install
changelog=CHANGELOG.md
source=("$pkgname::git+$url#tag=v$pkgver?signed")
sha256sums=('80ffc489ff60d7fc3d024840e91a8a8394f66a73c042bb3111c498cb7248f36e')
validpgpkeys=(50B75597F5FC854C23FDE72FFB202D2E76CC5DEC)

prepare() {
    export RUSTUP_TOOLCHAIN=stable
    cd "$pkgname"
    cargo fetch --locked --target host-tuple
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export AWS_LC_SYS_NO_JITTER_ENTROPY=1
    export LIBGIT2_NO_VENDOR=1
    cd "$pkgname"
    cargo build --frozen --release --all-features
}

check() {
    export RUSTUP_TOOLCHAIN=stable
    cd "$pkgname"
    cargo test --frozen --all-features --workspace -- \
        --skip introspection_cli_tests \
        --skip profile::sensitive::tests::load_warns_via_stderr_when_legacy_file_cannot_be_removed_after_migration \
        --skip shared::git_context::tests::it_can_create_git_context_commit_author_remote_url \
        --skip it_migrates_a_legacy_plaintext_credential \
        --skip command::dev::tests::supergraph_output_defaults_to_none \
        --skip commands::changeset::tests
}

package() {
    cd "$pkgname"
    install -Dv "target/release/$_pkg" -t "$pkgdir/usr/bin/"
    install -Dvm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dvm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
