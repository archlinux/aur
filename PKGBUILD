# Maintainer: Marcel W. Wysocki <maci.stgn@gmail.com>
pkgname=paseo-bun-bin
pkgver=0.22.4
pkgrel=3.1
pkgdesc='Paseo native Bun AOT desktop and daemon with Elysia, Tauri v2 and UI performance patches (release binaries)'
arch=('x86_64')
url='https://github.com/maci0/paseo-bun'
license=('Apache-2.0')
depends=('glibc>=2.39' 'libgcc' 'libstdc++' 'gtk3' 'webkit2gtk-4.1' 'openssl' 'zlib' 'git'
         'libxkbcommon' 'libxkbcommon-x11' 'libxcb' 'libatomic' 'vulkan-icd-loader' 'fontconfig' 'wayland')
optdepends=('openssh: SSH connections and Git remotes'
            'vulkan-driver: GPU rendering in paseo-gpui')
provides=("paseo-bun=$pkgver")
conflicts=('paseo-bun')
options=('!strip' '!debug')
_upstreamver=0.22.4
_distver=0.22.4-bun.3
_release=bun-aot-v${_distver}
source=("paseo-bun-desktop-${_distver}-linux-x64-aot-r${pkgrel}.tar.gz::${url}/releases/download/${_release}/paseo-bun-desktop-${_distver}-linux-x64-aot.tar.gz"
        "${url}/releases/download/${_release}/paseo-gpui-${_distver}-linux-x64.tar.gz")
sha256sums=('0a821ffcedb4414d9905a34e88ef02cf8abc038bb55af4f809c2586ebf1da983'
            '22c0a99b445dc78a7f56fa713afc8d33a2a33fa3747f09cfa234d6356677c504')

check() {
  [[ $("$srcdir/paseo-bun/paseo-bun" --version) == "$_upstreamver" ]]
  [[ $("$srcdir/paseo-bun/paseo-bun-desktop" --version) == "Paseo Bun Desktop $_distver" ]]
  local _gpui="$srcdir/paseo-gpui-linux-x64"
  ! ldd "$_gpui/bin/react-native-gpui-paseo-gpui" | grep 'not found'
}

package() {
  local _bundle="$srcdir/paseo-bun"
  local _gpui="$srcdir/paseo-gpui-linux-x64"
  install -dm755 "$pkgdir/usr/lib/paseo-bun" "$pkgdir/usr/bin"
  cp -a "$_bundle/." "$pkgdir/usr/lib/paseo-bun/"
  ln -s ../lib/paseo-bun/paseo-bun "$pkgdir/usr/bin/paseo-bun"
  ln -s ../lib/paseo-bun/paseo-bun-desktop "$pkgdir/usr/bin/paseo-bun-desktop"
  install -Dm644 "$_bundle/share/applications/sh.paseo.bun.desktop" "$pkgdir/usr/share/applications/sh.paseo.bun.desktop"
  install -Dm644 "$_bundle/share/icons/hicolor/256x256/apps/sh.paseo.bun.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/sh.paseo.bun.png"
  install -Dm644 "$_bundle/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  install -dm755 "$pkgdir/usr/lib/paseo-gpui"
  cp -a "$_gpui/bin" "$_gpui/lib" "$pkgdir/usr/lib/paseo-gpui/"
  cp -a "$_gpui/share/." "$pkgdir/usr/share/"
  ln -s ../lib/paseo-gpui/bin/paseo-gpui "$pkgdir/usr/bin/paseo-gpui"
}
