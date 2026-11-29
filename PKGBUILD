# Maintainer: patcito
pkgname=regina-app
pkgver=0.1.22
pkgrel=1
pkgdesc="Regina desktop terminal and coding-agent workspace (herdr-app)"
arch=('x86_64' 'aarch64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
depends=(
  'glibc'
  'gcc-libs'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'vulkan-icd-loader'
  'fontconfig'
  'freetype2'
  'hicolor-icon-theme'
)
makedepends=('cargo' 'clang' 'git' 'pkgconf' 'zig')
optdepends=(
  'regina-core: local persistent terminal daemon (herdr-core / hc)'
)
provides=('herdr-app')
conflicts=('herdr-app' 'regina-app-bin')
options=('!lto')
source=(
  "regina::git+https://github.com/patcito/regina.git#tag=v0.1.22"
  "herdr-app.desktop"
)
sha256sums=(
  'SKIP'
  '82726ecfb72844d223784284534f5ae0ac429fe36c6a596bcc5c00121825ba38'
)

prepare() {
  cd "${srcdir}/regina"
  git submodule update --init --depth 1 app/vendor/ghostty
  cd app
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "${srcdir}/regina/app"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  HERDR_APP_RELEASE=1 cargo build --frozen --release
}

package() {
  cd "${srcdir}/regina/app"
  install -Dm755 "target/release/herdr-app" "${pkgdir}/usr/bin/herdr-app"
  install -Dm644 "assets/icons/herdr-ui-icon-clean.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/herdr-app.svg"
  install -Dm644 "${srcdir}/herdr-app.desktop" "${pkgdir}/usr/share/applications/herdr-app.desktop"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "THIRD-PARTY-NOTICES" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES"
}
