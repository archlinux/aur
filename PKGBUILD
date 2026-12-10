# Maintainer: Aaron Bockelie <aaronsb@gmail.com>
pkgname=nomnum
pkgver=0.6.0
pkgrel=1
pkgdesc="A math arcade game for the terminal: eat the numbers that fit the rule, dodge the Snarks"
arch=('x86_64' 'aarch64')
url="https://github.com/aaronsb/${pkgname}"
license=('MIT')
# cpal plays the sound through ALSA (PipeWire and PulseAudio reach it
# through their ALSA plugins), so libasound is the one library beyond libc
# and libgcc the binary links.
depends=('alsa-lib' 'glibc' 'libgcc')
makedepends=('cargo')
# The tagged release's source archive, pinned by its checksum. The tag is
# also signed (keys/pgp/ holds the key), but the key is on no keyserver,
# so verifying it would stop yay on every machine that lacks the key.
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/aaronsb/${pkgname}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7bd1961fe6da4d44406a6cb3c005300c7c3166a708edeb969cb6b3ec0d88f762')
# Rust's own build settings are tuned in Cargo.toml; makepkg's LTO flags
# would only fight them.
options=('!lto' '!debug')

prepare() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --bin nomnum
}

check() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --workspace --release
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    install -Dm755 target/release/nomnum "${pkgdir}/usr/bin/nomnum"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 docs/design.md "${pkgdir}/usr/share/doc/${pkgname}/design.md"
}
