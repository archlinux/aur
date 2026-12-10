# Maintainer: Moins Technologies Inc. <https://github.com/Moins-Technologies-Inc>

pkgname=ouro-terminal
pkgver=0.1.7
pkgrel=1
pkgdesc="GPU-accelerated terminal emulator with native Zellij workspaces and Atuin history (Ourio)"
arch=('x86_64')
url="https://github.com/Moins-Technologies-Inc/Ourio"
license=('MIT')
depends=(
  'fontconfig'
  'freetype2'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libx11'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'zellij: default workspace multiplexer stack'
  'atuin: local shell history backend'
  'ouro-terminal-picker: interactive Zellij session picker'
  'vulkan-driver: hardware-accelerated Vulkan GPU rendering'
)
makedepends=('cargo' 'clang' 'mold')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Moins-Technologies-Inc/Ourio/archive/refs/tags/ourio-v${pkgver}.tar.gz")
sha512sums=('f548e3fd9b34b32166fea4b799a4aeb19f3d778e33b35b922fe9938872db23a2c0a8a85af55008635d07d4155d6cef04b3df1dd0157eae4edc482a798c81a399')
options=('!lto' '!debug')

# The source tree selects Rust 1.100.0 (rust-toolchain.toml) and links with
# clang + mold (.cargo/config.toml). RUSTUP_TOOLCHAIN is unset so the pin applies.

prepare() {
  unset RUSTUP_TOOLCHAIN
  cd "Ourio-ourio-v${pkgver}"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  unset RUSTUP_TOOLCHAIN
  export CARGO_TARGET_DIR=target
  cd "Ourio-ourio-v${pkgver}"
  cargo build --frozen --release -p rioterm
}

check() {
  # Library unit tests only: live Zellij transport and headless Wayland tests
  # require a running zellij binary and Wayland compositor.
  unset RUSTUP_TOOLCHAIN
  export CARGO_TARGET_DIR=target
  cd "Ourio-ourio-v${pkgver}"
  cargo test --frozen -p ourio-stack -p ourio-host --lib
}

package() {
  cd "Ourio-ourio-v${pkgver}"
  install -Dm755 target/release/rio "${pkgdir}/usr/bin/ourio"
  ln -s ourio "${pkgdir}/usr/bin/ouro-terminal"
  install -Dm644 packaging/desktop/ouro-terminal.desktop \
    "${pkgdir}/usr/share/applications/ouro-terminal.desktop"
  install -Dm644 packaging/icons/ouro-terminal.png \
    "${pkgdir}/usr/share/pixmaps/ouro-terminal.png"
  install -Dm644 packaging/icons/ouro-terminal-dark.png \
    "${pkgdir}/usr/share/pixmaps/ouro-terminal-dark.png"
  install -Dm644 packaging/icons/ouro-terminal.png \
    "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/ouro-terminal.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 docs/ourio/README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
