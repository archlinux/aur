pkgname=baml
pkgver=0.4.2
pkgrel=1
pkgdesc="BAML wrapper - toolchain manager and launcher (built from source)"
arch=('x86_64' 'aarch64')
url="https://github.com/BoundaryML/baml"
license=('Apache-2.0')
# Stripping destroys the packed payload. Cargo owns optimization/debug settings;
# Arch's GCC LTO objects cannot be linked by Rust's LLVM linker.
options=('!strip' '!lto' '!debug')
makedepends=('rust' 'cargo' 'cmake' 'gcc' 'python')
provides=('baml')
conflicts=('baml-bin')

source=("$pkgname-$pkgver.tar.gz::https://github.com/BoundaryML/baml/archive/refs/tags/baml-wrapper-0.4.2.tar.gz")
sha256sums=('d6b8dcf8202e2ce4d523f2680b26e30aae0b12cd8e4d0007675b9c9f44ce0dc9')

prepare() {
    cd "baml-baml-wrapper-0.4.2/baml_language"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked
}

build() {
    cd "baml-baml-wrapper-0.4.2/baml_language"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    # GitHub source archives have no .git metadata; compiler and host must agree.
    export BAML_GIT_SHA=ff2680ca3047f25e00bd60898a7d540b96fbc77a
    cargo build --release --frozen --bin baml-cli --bin baml-pack-host
    python wrapper/build \
        --cli target/release/baml-cli \
        --pack-host target/release/baml-pack-host \
        --no-self-update \
        --output target/release/baml
}

package() {
    cd "baml-baml-wrapper-0.4.2/baml_language"
    install -Dm755 "target/release/baml" "$pkgdir/usr/bin/baml"
}
