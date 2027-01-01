# Maintainer: patcito
pkgname=regina-core
pkgver=0.1.81
pkgrel=1
pkgdesc="Regina persistent terminal daemon and CLI (regina-core / rgn)"
arch=('x86_64' 'aarch64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
depends=('glibc' 'gcc-libs')
makedepends=('cargo' 'git' 'zig')
conflicts=('regina-core-bin')
# The CLI's name: change it here only.
_cli=rgn
options=('!lto')
source=("regina::git+https://github.com/patcito/regina.git#tag=v0.1.81")
sha256sums=('SKIP')

prepare() {
  cd "${srcdir}/regina"
  git submodule update --init --depth 1 shared/vendor/ghostty
  cd server
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "${srcdir}/regina/server"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p regina
}

package() {
  cd "${srcdir}/regina/server"
  install -Dm755 "target/release/regina-core" "${pkgdir}/usr/bin/regina-core"
  # The CLI is a link beside the core.
  ln -s regina-core "${pkgdir}/usr/bin/${_cli}"
  install -Dm755 "../scripts/agent-resume/agent-resume-hook" "${pkgdir}/usr/share/regina/agent-resume-hook"
  install -Dm644 "../LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  if [ -f THIRD-PARTY-NOTICES ]; then
    install -Dm644 THIRD-PARTY-NOTICES "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES"
  fi
}
