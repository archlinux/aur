# Maintainer: MiaoZkai <a123456qwe1911@outlook.com>
# Unofficial community build for OpenRemote 0.5.0 Linux Wayland host fixes.
# Uses the prebuilt binary tree from the GitHub release published by MiaoZeKai.
pkgname=openremote-wayland-fix-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="OpenRemote Linux Wayland/KDE/Denial fix（AI开发, unofficial）"
arch=('x86_64')
url="https://github.com/MiaoZeKai/open-remote"
license=('GPL-3.0-only')
depends=('openremote-bin>=0.4.2' 'avahi' 'libportal')
optdepends=('ffmpeg: 可选的系统 ffmpeg 命令行/解码工具（运行时使用 OpenRemote 自带 FFmpeg 库）')
provides=('openremote-wayland-fix')
conflicts=('openremote-wayland-fix')
options=('!strip' '!debug')
install='openremote-wayland-fix.install'
source=("https://github.com/MiaoZeKai/open-remote/releases/download/v0.5.0-wayland-fix-1/openremote-wayland-fix-${pkgver}.tar.zst")
sha256sums=('49af6cb28041c13eb7e01ecdb41197e5b239239ab8e39a7edc80e323968cdb3e')

package() {
  cp -a --no-preserve=ownership "$srcdir/opt" "$pkgdir/"
  cp -a --no-preserve=ownership "$srcdir/usr" "$pkgdir/"
}
