# Maintainer: Aaron Bockelie <aaronsb@gmail.com>
pkgname=nomnum
pkgver=0.4.0
pkgrel=1
pkgdesc="A math arcade game for the terminal: eat the numbers that fit the rule, dodge the Snarks"
arch=('x86_64' 'aarch64')
url="https://github.com/aaronsb/${pkgname}"
license=('MIT')
# cpal plays the sound through ALSA (PipeWire and PulseAudio reach it
# through their ALSA plugins), so libasound is the one library beyond libc
# and libgcc the binary links.
depends=('alsa-lib' 'glibc' 'libgcc')
makedepends=('cargo' 'git')
# The release tag is signed with this key. makepkg checks the signature
# before it builds; import the key once from the copy beside this file:
#   gpg --import keys/pgp/*.asc
validpgpkeys=('33F9B54FD2A4B6A4110749B3BA464FC9847A832A')
source=("git+https://github.com/aaronsb/${pkgname}.git#tag=v${pkgver}?signed")
sha256sums=('SKIP')
# Rust's own build settings are tuned in Cargo.toml; makepkg's LTO flags
# would only fight them.
options=('!lto' '!debug')

prepare() {
    cd "${srcdir}/${pkgname}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${srcdir}/${pkgname}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --bin nomnum
}

check() {
    cd "${srcdir}/${pkgname}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --workspace --release
}

package() {
    cd "${srcdir}/${pkgname}"
    install -Dm755 target/release/nomnum "${pkgdir}/usr/bin/nomnum"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 docs/design.md "${pkgdir}/usr/share/doc/${pkgname}/design.md"
}
