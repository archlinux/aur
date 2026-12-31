# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-desktop-bin
pkgver=0.17.0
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
sha256sums_x86_64=('a1895396f05e2464ef3ff1687b5f1973c87d75012c5a9490db1a5f0a1b4ad9de')
sha256sums_aarch64=('2357e588fa56008bd1e4256006d5b8f5769593a77b8055bd1e5ac6eabaf8e9ab')

check() {
  cd "$srcdir/usr"
  [[ $(./bin/mcbtodo-desktop --version) == "mcbtodo-desktop $pkgver" ]] &&
    [[ $(./bin/mcbtodo-desktop --build-info) == '{"version":"0.17.0","sdk":"0.17.0","workspace_ipc":13,"workspace_contract":"segments-v2.plan-set-v2.vault-v1.errors-v1"}' ]] &&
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
