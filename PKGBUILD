# Maintainer: Jasmeet (Jazz) Bhatia
pkgname=jerc
pkgver=0.6.78
pkgrel=2
pkgdesc='Keyboard-driven terminal email client written in Rust'
arch=('x86_64')
url='https://github.com/HiFiveJazz/jerc'
license=('GPL-3.0-only')

depends=('ca-certificates')
makedepends=('cargo' 'rust')
optdepends=(
  'gnupg: OpenPGP encryption, decryption, and digital signatures'
  'libsecret: system keyring integration via Secret Service'
  'poppler: render PDF attachment previews with pdftoppm'
  'xdg-utils: open links in the default browser'
)
# Keep makepkg's GCC LTO disabled for native cryptography objects linked
# by Rust/lld; Cargo's release-profile LTO remains enabled.
options=('!lto')

conflicts=('jerc-bin')

source=(
  "${pkgname}-v${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
)

# Replace after publishing v0.6.1 using updpkgsums.
sha256sums=('50f32bdcad00a2654b773e9a6042e050de1cd30044483f4ca639ec54a743bba8')

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen
}

check() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --release --frozen
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  install -Dm755 target/release/jerc \
    "${pkgdir}/usr/bin/jerc"

  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/jerc/LICENSE"

  install -Dm644 README.md \
    "${pkgdir}/usr/share/doc/jerc/README.md"

  install -Dm644 config.example.toml \
    "${pkgdir}/usr/share/doc/jerc/config.example.toml"

  if [[ -d licenses ]]; then
    install -d "${pkgdir}/usr/share/licenses/jerc"
    cp -a licenses/. "${pkgdir}/usr/share/licenses/jerc/"
  fi
}
