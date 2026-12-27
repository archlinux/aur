# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-desktop
pkgver=0.12.0
pkgrel=1
pkgdesc='Desktop client for mcbtodo workspaces'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo-desktop'
license=('Apache-2.0')
depends=('mcbtodo-workspace-ipc-12-segments-v2.plan-set-v1.vault-v1' 'glibc' 'gcc-libs' 'libxkbcommon' 'libxkbcommon-x11'
         'fontconfig' 'freetype2' 'noto-fonts' 'noto-fonts-cjk' 'wayland' 'libxcb'
         'libx11' 'vulkan-icd-loader' 'vulkan-driver')
makedepends=('cargo')
options=('!lto')
source=("$pkgname-$pkgver-source.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('54423843083dbfa4b4cf96747d28e250323f53c66cb843e03acce3070c9fb209')

build() {
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src"
  cd "$srcdir/$pkgname-$pkgver"
  cargo build --locked --release --target-dir target --bin mcbtodo-desktop
  [[ $(target/release/mcbtodo-desktop --build-info) == '{"version":"0.12.0","sdk":"0.12.0","workspace_ipc":12,"workspace_contract":"segments-v2.plan-set-v1.vault-v1"}' ]]
}

check() {
  cd "$srcdir/$pkgname-$pkgver/target/release"
  [[ $(./mcbtodo-desktop --version) == "mcbtodo-desktop $pkgver" ]] &&
    [[ $(./mcbtodo-desktop --build-info) == '{"version":"0.12.0","sdk":"0.12.0","workspace_ipc":12,"workspace_contract":"segments-v2.plan-set-v1.vault-v1"}' ]]
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 target/release/mcbtodo-desktop "$pkgdir/usr/bin/mcbtodo-desktop"
  install -Dm644 distro/mcbtodo.desktop "$pkgdir/usr/share/applications/mcbtodo.desktop"
  install -Dm644 distro/mcbtodo.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/mcbtodo.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 THIRD-PARTY-NOTICES.md "$pkgdir/usr/share/licenses/$pkgname/third-party-notices.md"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  printf '%s\n' '{
  "workspace_contract": "segments-v2.plan-set-v1.vault-v1",
  "workspace_ipc": 12
}' > "$pkgdir/usr/share/doc/$pkgname/requires.json"
}
