# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-desktop
pkgver=0.10.0
pkgrel=1
pkgdesc='Desktop client for mcbtodo workspaces'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo-desktop'
license=('Apache-2.0')
depends=('mcbtodo-workspace-ipc-5' 'glibc' 'gcc-libs' 'libxkbcommon' 'libxkbcommon-x11'
         'fontconfig' 'freetype2' 'noto-fonts' 'noto-fonts-cjk' 'wayland' 'libxcb'
         'libx11' 'vulkan-icd-loader' 'vulkan-driver')
makedepends=('cargo')
options=('!lto')
source=("$pkgname-$pkgver-source.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('335400b07e16af7f6506701e90e0ecbdfc7a491735aa70974b28a4a4974c99ea')

build() {
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src"
  cd "$srcdir/$pkgname-$pkgver"
  cargo build --locked --release --target-dir target --bin mcbtodo-desktop
  [[ $(target/release/mcbtodo-desktop --build-info) == '{"version":"0.10.0","sdk":"0.10.0","workspace_ipc":5}' ]]
}

check() {
  cd "$srcdir/$pkgname-$pkgver/target/release"
  [[ $(./mcbtodo-desktop --version) == "mcbtodo-desktop $pkgver" ]] &&
    [[ $(./mcbtodo-desktop --build-info) == '{"version":"0.10.0","sdk":"0.10.0","workspace_ipc":5}' ]]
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
  "workspace_ipc": 5
}' > "$pkgdir/usr/share/doc/$pkgname/requires.json"
}
