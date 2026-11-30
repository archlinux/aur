# Maintainer: patcito
pkgname=regina-core
pkgver=0.1.27
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (herdr-core / rgn, hc kept as an alias)"
arch=('x86_64' 'aarch64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
depends=('glibc' 'gcc-libs')
makedepends=('cargo' 'git' 'zig')
provides=('herdr-core')
conflicts=('herdr-core' 'regina-core-bin')
# The CLI's name: change it here only.
_cli=rgn
_legacy_cli=hc
options=('!lto')
source=("regina::git+https://github.com/patcito/regina.git#tag=v0.1.27")
sha256sums=('SKIP')

prepare() {
  cd "${srcdir}/regina"
  git submodule update --init --depth 1 core/vendor/ghostty
  cd core
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "${srcdir}/regina/core"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p herdr-core
}

package() {
  cd "${srcdir}/regina/core"
  install -Dm755 "target/release/herdr-core" "${pkgdir}/usr/bin/herdr-core"
  # The CLI's name, and its name before 0.1.27 (scripts and other machines call it).
  local _name
  for _name in "${_cli}" "${_legacy_cli}"; do
    ln -s herdr-core "${pkgdir}/usr/bin/${_name}"
  done
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "crates/herdr-core/THIRD-PARTY-NOTICES" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES"
}
