# Maintainer: JinHaoliag <JinHaoliag@qq.com>
# Upstream: https://github.com/s1dashu/quiet-md

pkgname=quiet-md-official-bin
pkgver=0.2.1
pkgrel=1
pkgdesc='Local-first Markdown notes editor and scriptable CLI (official prebuilt Arch package)'
arch=('x86_64')
url='https://quiet.md'
license=('MIT')
depends=(
  'fontconfig'
  'hicolor-icon-theme'
  'libx11'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'wayland'
  'xdg-utils'
)
optdepends=(
  'noto-fonts: 界面字体 Noto Sans'
  'noto-fonts-cjk: 中文界面和文档需要的 Noto Sans CJK'
  'xdg-desktop-portal: 打开/保存文件时的选择框'
  'vulkan-intel: Intel 显卡的 Vulkan 驱动'
  'vulkan-radeon: AMD 显卡的 Vulkan 驱动'
  'vulkan-nouveau: NVIDIA 开源驱动的 Vulkan 支持'
  'nvidia-utils: NVIDIA 专有驱动的 Vulkan 支持'
  'vulkan-swrast: 没有 GPU 驱动时的软件 Vulkan（虚拟机/容器）'
)
provides=("quiet-md=$pkgver")
conflicts=('quiet-md' 'quiet-md-bin')
options=(!strip !debug)

_url="https://github.com/s1dashu/quiet-md/releases/download/v$pkgver"
_archive="quiet-md-$pkgver-x86_64.pkg.tar.zst"
source=("$_archive::$_url/quiet-md-bin-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('b368a385308ba1024bb615038367276c86afafd0a1e331ce52cf15f4a9d0ae57')
noextract=("$_archive")

package() {
  bsdtar -xf "$srcdir/$_archive" -C "$pkgdir" \
    --exclude='.PKGINFO' \
    --exclude='.MTREE' \
    --exclude='.BUILDINFO' \
    --exclude='.INSTALL'

  if [[ $pkgname != quiet-md-bin ]]; then
    mv "$pkgdir/usr/share/licenses/quiet-md-bin" \
       "$pkgdir/usr/share/licenses/$pkgname"
  fi
}
