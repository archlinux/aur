# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-desktop-bin
pkgver=0.15.0
pkgrel=1
pkgdesc='Desktop client for mcbtodo workspaces (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo-desktop'
license=('Apache-2.0')
depends=('mcbtodo-bin' 'mcbtodo-workspace-ipc-13-segments-v2.plan-set-v2.vault-v1.errors-v1' 'glibc' 'gcc-libs' 'libxkbcommon' 'libxkbcommon-x11'
         'fontconfig' 'freetype2' 'noto-fonts' 'noto-fonts-cjk' 'wayland' 'libxcb'
         'libx11' 'vulkan-icd-loader' 'vulkan-driver')
provides=("mcbtodo-desktop=$pkgver")
conflicts=('mcbtodo-desktop')
options=('!strip' '!debug')
_release="$url/releases/download/v$pkgver"
source_x86_64=("mcbtodo-desktop-$pkgver-linux-x86_64.tar.gz::$_release/mcbtodo-desktop-linux-x86_64.tar.gz")
source_aarch64=("mcbtodo-desktop-$pkgver-linux-aarch64.tar.gz::$_release/mcbtodo-desktop-linux-aarch64.tar.gz")
sha256sums_x86_64=('4cfd2462a7260f9cb71815ba76c4b28b908dabd8260c5e6a7b16671947fbc62e')
sha256sums_aarch64=('1fdb53f2be9de61fd901790f0c383774dee0684005ec2e76b1d2627e308ffae6')

check() {
  cd "$srcdir/usr"
  [[ $(./bin/mcbtodo-desktop --version) == "mcbtodo-desktop $pkgver" ]] &&
    [[ $(./bin/mcbtodo-desktop --build-info) == '{"version":"0.15.0","sdk":"0.15.0","workspace_ipc":13,"workspace_contract":"segments-v2.plan-set-v2.vault-v1.errors-v1"}' ]] &&
    [[ $(<share/doc/mcbtodo-desktop/requires.json) == '{
  "workspace_contract": "segments-v2.plan-set-v2.vault-v1.errors-v1",
  "workspace_ipc": 13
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
