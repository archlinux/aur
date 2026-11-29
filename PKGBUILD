# Maintainer: JinHaoliag <JinHaoliag@qq.com>
# Upstream: https://github.com/s1dashu/quiet-md
#
# 上游用 nfpm 直接发布 Arch 预构建包（release 里的 quiet-md-bin-*.pkg.tar.zst），
# 这里不编译：下载官方包，解开后重新打成 pacman 包。
#
# 安装内容：
#   /usr/bin/quiet_md                           GUI（Rust + GPUI）
#   /usr/bin/quiet                              CLI
#   /usr/share/applications/com.s1dashu.quietmd.desktop
#   /usr/share/icons/hicolor/512x512/apps/com.s1dashu.quietmd.png
#   /usr/share/licenses/quiet-md-official-bin/  LICENSE、THIRD_PARTY.md
#
# 为什么叫 official-bin：AUR 上已有的 quiet-md-bin（0.1.14）是解官方 AppImage，
# 本包装的是上游专门为 Arch 发布的包。两者都提供 /usr/bin/quiet_md，文件重叠，
# 所以同时对 quiet-md 和 quiet-md-bin 声明冲突。
#
# 官方包的 .PKGINFO 依赖已按 ldd + dlopen 核对：GUI 直接链接 libxcb、
# libxcb-xkb（在 libxcb 包里）、libxkbcommon、libxkbcommon-x11、fontconfig，
# 并 dlopen libX11-xcb（在 libx11 包里）、libwayland-client（wayland）、
# libvulkan.so.1（vulkan-icd-loader）。二进制是 glibc 2.35 基线（Ubuntu 22.04
# 构建），Arch 的 glibc 2.44 兼容；glibc/libgcc 由 base 保证，不重复声明。

pkgname=quiet-md-official-bin
pkgver=0.2.0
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

# 二进制已经是 strip 过的，也不需要调试包
options=(!strip !debug)

# 上游发布包内的 pkgrel 固定为 1；$pkgrel 只用于本地重新打包，
# 不要让 pkgrel 升级改到下载地址。
_url="https://github.com/s1dashu/quiet-md/releases/download/v$pkgver"
# 本地源文件名特意与构建产物（quiet-md-official-bin-...）不同：
# 否则 makepkg 会把产物当成已下载的源码，下次构建校验必然失败。
_archive="quiet-md-$pkgver-x86_64.pkg.tar.zst"
source=("$_archive::$_url/quiet-md-bin-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('cf52167dbdb668a9d3a3a61ad734a80f8039a76bdb9ef9e47ed2d015b1ffbe6e')
noextract=("$_archive")

package() {
  # 官方包内部就是 $pkgdir 的目录结构，直接解开；
  # .PKGINFO/.MTREE 是上游包自己的元数据，由 makepkg 重新生成，不要带进来。
  bsdtar -xf "$srcdir/$_archive" -C "$pkgdir" \
    --exclude='.PKGINFO' \
    --exclude='.MTREE' \
    --exclude='.BUILDINFO' \
    --exclude='.INSTALL'

  # 上游把许可证装在 /usr/share/licenses/quiet-md-bin/，
  # 按 Arch 惯例要放到与 pkgname 同名的目录下。
  if [[ $pkgname != quiet-md-bin ]]; then
    mv "$pkgdir/usr/share/licenses/quiet-md-bin" \
       "$pkgdir/usr/share/licenses/$pkgname"
  fi
}
