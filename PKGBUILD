# Maintainer: illusory <becomeillusory@gmail.com>
# 自用维护：重打包 umbriel（Noctalia 团队的 Wayland 合成器）。
#   源码由 aur-auto-update CI 用 cachyos-v3 容器编译出 .pkg.tar.zst 发到本仓库
#   GitHub Release（tag: umbriel-latest），这里只做解包重装。版本随上游 git
#   rev-count 单调递增（0.1.0.r<N>.g<sha>），含字母段不能走字典序比较，包脚本
#   用字符串相等判更新。sha256 锁构建时产物，source 走 gh-proxy 加速。
pkgname=umbriel-git-v3-bin
pkgver=0.1.0.r1734.g3d9065d
pkgrel=1
pkgdesc='A Wayland compositor built on wlroots（自用维护，CI 自编译 x86-64-v3 重打包版）'
arch=('x86_64')
url='https://github.com/noctalia-dev/umbriel'
# GitHub 下载加速镜像；换镜像可 makepkg GH_MIRROR=https://另一镜像/
_gh_mirror="${GH_MIRROR:-https://cdn.gh-proxy.org/}"
_gh_mirror="${_gh_mirror%/}/"
license=('MIT')
depends=(
  'glibc' 'gcc-libs' 'cairo' 'pango' 'jemalloc' 'lcms2' 'libdrm' 'libdisplay-info'
  'libei' 'libglvnd' 'libinput' 'libxcb' 'xcb-util-wm' 'libxkbcommon' 'mesa'
  'pixman' 'systemd-libs' 'tomlplusplus' 'wayland' 'wlroots0.20'
)
optdepends=(
  'xorg-xwayland: X11 application support when general.xwayland is enabled'
  'xdg-desktop-portal-umbriel: ScreenCast / Screenshot / InputCapture portal backend'
  'ttf-font: a usable font stack for internal overlays and config diagnostics'
)
provides=('umbriel')
conflicts=('umbriel' 'umbriel-git')
source=("${pkgname}-${pkgver}.pkg.tar.zst::${_gh_mirror}https://github.com/Become-ILLUSORY/aur-auto-update/releases/download/umbriel-latest/umbriel-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums=('697dc71b1be6e219916059db674f98db8033c30bb79bd8f268806eba3a973c55')

package() {
  bsdtar -xf "$srcdir/${pkgname}-${pkgver}.pkg.tar.zst" \
    -C "$pkgdir" --exclude '.PKGINFO' --exclude '.MTREE' --exclude '.BUILDINFO'
}
