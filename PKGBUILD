# Maintainer: dax
#
# Generated from anomalyco/switchblade packaging/aur by scripts/release-aur.sh,
# which sets pkgver, the release service's linux-x64 file URL, and the
# checksums for each release.
pkgname=switchblade-bin
pkgver=0.1.20
pkgrel=1
pkgdesc='Keyboard launcher for apps, files, and clipboard history'
arch=('x86_64')
url='https://github.com/anomalyco/switchblade'
license=('MIT')
# Linked: cairo, fontconfig, freetype2, glibc, harfbuzz, libgcc (libgcc_s),
# libpng, libxcb, libxkbcommon, wayland. Used at runtime: curl,
# vulkan-icd-loader (loaded by wgpu-native), hicolor-icon-theme.
depends=(
  'cairo' 'curl' 'fontconfig' 'freetype2' 'glibc' 'harfbuzz'
  'hicolor-icon-theme' 'libgcc' 'libpng' 'libxcb' 'libxkbcommon'
  'vulkan-icd-loader' 'wayland'
)
optdepends=(
  'vulkan-driver: GPU rendering'
  'wl-clipboard: clipboard support on Wayland'
  'xclip: clipboard support on X11'
  'xdg-utils: open files and URLs'
  'libnotify: desktop notifications'
  'libxkbcommon-x11: custom X11 keymaps (xmodmap, xkbcomp)'
)
provides=('switchblade')
conflicts=('switchblade')
options=('!strip' '!debug')
source=(
  'switchblade.desktop'
  'LICENSE'
  'LICENSE.bwasm'
  'switchblade-512.png'
  'switchblade-1024.png'
)
source_x86_64=("switchblade-${pkgver}-linux-x64::https://anoma.ly/release/switchblade/files/e5d4efcb3c25cd93a48c003b33c55bed78f9b6d0042f0abc2b94740597186c0d/switchblade-0.1.20-linux-x64")
sha256sums=('93f2be5b684ec92fd4e2e8c6cc26db06e03352281092d33d93d65158c5382d33'
            'b1fe69afe2f6fe0884efc8936dab69bbdf3a319b3828a965ee1304fbd6a60021'
            '4994c24b5bbb85529407e8cd0211efcf819236899d2c911cbdb18c00f231273a'
            'e91c896360207956863e262766bfe4cfff27ad5670b62380b67ff84f66b7afab'
            '1bd171b78dffb38dd3ad600e99bdc09bc9bce418f4aaa1411f76fabd28402aa4')
sha256sums_x86_64=('e5d4efcb3c25cd93a48c003b33c55bed78f9b6d0042f0abc2b94740597186c0d')

package() {
  install -Dm755 "switchblade-${pkgver}-linux-x64" "$pkgdir/usr/bin/switchblade"
  install -Dm644 switchblade.desktop "$pkgdir/usr/share/applications/switchblade.desktop"
  # hicolor-icon-theme's index.theme lists 512x512 and 512x512@2 (not 1024x1024);
  # keep 1024x1024 as well to match the .deb and .rpm packages.
  install -Dm644 switchblade-512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/switchblade.png"
  install -Dm644 switchblade-1024.png "$pkgdir/usr/share/icons/hicolor/512x512@2/apps/switchblade.png"
  install -Dm644 switchblade-1024.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/switchblade.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 LICENSE.bwasm "$pkgdir/usr/share/licenses/$pkgname/LICENSE.bwasm"
}
