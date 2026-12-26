# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-desktop
pkgver=0.11.3
pkgrel=1
pkgdesc='Desktop client for mcbtodo workspaces'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo-desktop'
license=('Apache-2.0')
depends=('mcbtodo-workspace-ipc-9' 'glibc' 'gcc-libs' 'libxkbcommon' 'libxkbcommon-x11'
         'fontconfig' 'freetype2' 'noto-fonts' 'noto-fonts-cjk' 'wayland' 'libxcb'
         'libx11' 'vulkan-icd-loader' 'vulkan-driver')
makedepends=('cargo')
options=('!lto')
source=("$pkgname-$pkgver-source.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('63f29d7be55648448b9de21111e95937ff39f09644acc074bf2eb673a9a95d90')

build() {
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src"
  cd "$srcdir/$pkgname-$pkgver"
  cargo build --locked --release --target-dir target --bin mcbtodo-desktop
  [[ $(target/release/mcbtodo-desktop --build-info) == '{"version":"0.11.3","sdk":"0.11.1","workspace_ipc":9}' ]]
}

check() {
  cd "$srcdir/$pkgname-$pkgver/target/release"
  [[ $(./mcbtodo-desktop --version) == "mcbtodo-desktop $pkgver" ]] &&
    [[ $(./mcbtodo-desktop --build-info) == '{"version":"0.11.3","sdk":"0.11.1","workspace_ipc":9}' ]]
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
  "workspace_ipc": 9
}' > "$pkgdir/usr/share/doc/$pkgname/requires.json"
}
