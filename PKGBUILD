# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-desktop
pkgver=0.14.0
pkgrel=1
pkgdesc='Desktop client for mcbtodo workspaces'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo-desktop'
license=('Apache-2.0')
depends=('mcbtodo-workspace-ipc-13-segments-v2.plan-set-v2.vault-v1.errors-v1' 'glibc' 'gcc-libs' 'libxkbcommon' 'libxkbcommon-x11'
         'fontconfig' 'freetype2' 'noto-fonts' 'noto-fonts-cjk' 'wayland' 'libxcb'
         'libx11' 'vulkan-icd-loader' 'vulkan-driver')
makedepends=('cargo')
options=('!lto')
source=("$pkgname-$pkgver-source.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('f7407ce578ab7b0c8d574ea9ad4e01d7e3b0c79186c4aba77d8afd2a607662ed')

build() {
  # Keep original Cargo flags and avoid embedding the local builder's paths.
  local -a flags=()
  if [[ -n ${CARGO_ENCODED_RUSTFLAGS:-} ]]; then
    flags+=("$CARGO_ENCODED_RUSTFLAGS")
  elif [[ -n ${RUSTFLAGS:-} ]]; then
    read -ra flags <<< "$RUSTFLAGS"
  fi
  flags+=("--remap-path-prefix=$HOME=/build/home"
          "--remap-path-prefix=${CARGO_HOME:-$HOME/.cargo}=/build/cargo"
          "--remap-path-prefix=${RUSTUP_HOME:-$HOME/.rustup}=/build/rustup"
          "--remap-path-prefix=$srcdir=/usr/src")
  local IFS=$'\x1f'
  export CARGO_ENCODED_RUSTFLAGS="${flags[*]}"
  cd "$srcdir/$pkgname-$pkgver"
  cargo build --locked --release --target-dir target --bin mcbtodo-desktop
  [[ $(target/release/mcbtodo-desktop --build-info) == '{"version":"0.14.0","sdk":"0.14.0","workspace_ipc":13,"workspace_contract":"segments-v2.plan-set-v2.vault-v1.errors-v1"}' ]]
}

check() {
  cd "$srcdir/$pkgname-$pkgver/target/release"
  [[ $(./mcbtodo-desktop --version) == "mcbtodo-desktop $pkgver" ]] &&
    [[ $(./mcbtodo-desktop --build-info) == '{"version":"0.14.0","sdk":"0.14.0","workspace_ipc":13,"workspace_contract":"segments-v2.plan-set-v2.vault-v1.errors-v1"}' ]]
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 target/release/mcbtodo-desktop "$pkgdir/usr/bin/mcbtodo-desktop"
  install -Dm644 distro/mcbtodo.desktop "$pkgdir/usr/share/applications/mcbtodo.desktop"
  install -Dm644 distro/mcbtodo.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/mcbtodo.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 THIRD-PARTY-NOTICES.md "$pkgdir/usr/share/licenses/$pkgname/third-party-notices.md"
  install -Dm644 distro/README-linux.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  printf '%s\n' '{
  "workspace_contract": "segments-v2.plan-set-v2.vault-v1.errors-v1",
  "workspace_ipc": 13
}' > "$pkgdir/usr/share/doc/$pkgname/requires.json"
}
