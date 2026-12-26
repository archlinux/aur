# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-desktop-bin
pkgver=0.11.3
pkgrel=1
pkgdesc='Desktop client for mcbtodo workspaces (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo-desktop'
license=('Apache-2.0')
depends=('mcbtodo-workspace-ipc-9' 'glibc' 'gcc-libs' 'libxkbcommon' 'libxkbcommon-x11'
         'fontconfig' 'freetype2' 'noto-fonts' 'noto-fonts-cjk' 'wayland' 'libxcb'
         'libx11' 'vulkan-icd-loader' 'vulkan-driver')
provides=("mcbtodo-desktop=$pkgver")
conflicts=('mcbtodo-desktop')
options=('!strip' '!debug')
_release="$url/releases/download/v$pkgver"
source_x86_64=("mcbtodo-desktop-$pkgver-linux-x86_64.tar.gz::$_release/mcbtodo-desktop-linux-x86_64.tar.gz")
source_aarch64=("mcbtodo-desktop-$pkgver-linux-aarch64.tar.gz::$_release/mcbtodo-desktop-linux-aarch64.tar.gz")
sha256sums_x86_64=('02d1722ce2b5e3fa51046fa3cfc1093f498b10e252afc386f39d2835d29e98c7')
sha256sums_aarch64=('7ca774c5394cca62e6f2c74f034cd0587c16b0b8c254b187ae0f77823107e7e5')

check() {
  cd "$srcdir/usr"
  [[ $(./bin/mcbtodo-desktop --version) == "mcbtodo-desktop $pkgver" ]] &&
    [[ $(./bin/mcbtodo-desktop --build-info) == '{"version":"0.11.3","sdk":"0.11.1","workspace_ipc":9}' ]] &&
    [[ $(<share/doc/mcbtodo-desktop/requires.json) == '{
  "workspace_ipc": 9
}' ]]
}

package() {
  cd "$srcdir"
  install -Dm755 usr/bin/mcbtodo-desktop "$pkgdir/usr/bin/mcbtodo-desktop"
  local file
  for file in usr/share/applications/mcbtodo.desktop usr/share/icons/hicolor/scalable/apps/mcbtodo.svg \
              usr/share/doc/mcbtodo-desktop/{README.md,requires.json} \
              usr/share/licenses/mcbtodo-desktop/{LICENSE,third-party-notices.md}; do
    install -Dm644 "$file" "$pkgdir/$file"
  done
}
