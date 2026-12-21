# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo-desktop-bin
pkgver=0.10.0
pkgrel=1
pkgdesc='Desktop client for mcbtodo workspaces (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo-desktop'
license=('Apache-2.0')
depends=('mcbtodo-workspace-ipc-5' 'glibc' 'gcc-libs' 'libxkbcommon' 'libxkbcommon-x11'
         'fontconfig' 'freetype2' 'noto-fonts' 'noto-fonts-cjk' 'wayland' 'libxcb'
         'libx11' 'vulkan-icd-loader' 'vulkan-driver')
provides=("mcbtodo-desktop=$pkgver")
conflicts=('mcbtodo-desktop')
options=('!strip' '!debug')
_release="$url/releases/download/v$pkgver"
source_x86_64=("mcbtodo-desktop-$pkgver-linux-x86_64.tar.gz::$_release/mcbtodo-desktop-linux-x86_64.tar.gz")
source_aarch64=("mcbtodo-desktop-$pkgver-linux-aarch64.tar.gz::$_release/mcbtodo-desktop-linux-aarch64.tar.gz")
sha256sums_x86_64=('e6359590a4cdce087dc07d8b28c091de420fec52f915f9811d5be1bff46f30e3')
sha256sums_aarch64=('b127d715a58c4f9d12c1bd87a446c451a431d36df8cf57314125d1f831b8a8cb')

check() {
  cd "$srcdir/usr"
  [[ $(./bin/mcbtodo-desktop --version) == "mcbtodo-desktop $pkgver" ]] &&
    [[ $(./bin/mcbtodo-desktop --build-info) == '{"version":"0.10.0","sdk":"0.10.0","workspace_ipc":5}' ]] &&
    [[ $(<share/doc/mcbtodo-desktop/requires.json) == '{
  "workspace_ipc": 5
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
