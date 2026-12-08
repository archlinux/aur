# Maintainer: illusory <becomeillusory@gmail.com>
# 自用维护：Zed 汉化版的 x86-64-v3 自编译重打包版。
#   与 zed-private-bin 的区别：
#     zed-private-bin  = 重打包 x6nux-oss/zed-globalization 的通用 x86_64 产物
#     zed-v3-bin       = 重打包 Become-ILLUSORY/zed-v3-build 的 x86-64-v3 自编译产物
#   两者提供同名软件（provides=zed），只能装其一，故显式 conflicts。
#
#   上游是 .pkg.tar.zst（已是完整 pacman 包），直接解包重装，
#   布局由我们的构建脚本按官方 docs/src/development/linux.md 决定：
#     usr/bin/zed            <- CLI
#     usr/lib/zed/zed-editor <- GUI 主程序
#   自动更新在上游编译期用 ZED_UPDATE_EXPLANATION 关掉，升级走 pacman。
#
#   硬件要求：x86-64-v3（AVX2/FMA/BMI2），即 Intel Haswell(2013)+ /
#   AMD Excavator(2015)+ / 全部 Zen。更老的 CPU 会 SIGILL。
pkgname=zed-v3-bin
pkgver=1.31.0
pkgrel=1
pkgdesc='Zed 编辑器汉化版（x86-64-v3 自编译重打包，需 AVX2 及以上 CPU）'
arch=('x86_64')
url='https://github.com/Become-ILLUSORY/zed-v3-build'
license=('AGPL-3.0-or-later' 'Apache-2.0' 'GPL-3.0-or-later')
depends=(
  'alsa-lib' 'fontconfig' 'glib2' 'glibc' 'gcc-libs'
  'gtk3' 'libx11' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'libxkbfile'
  'mesa' 'openssl' 'pipewire' 'sqlite' 'systemd-libs'
  'vulkan-icd-loader' 'wayland' 'zstd'
)
optdepends=('org.freedesktop.secrets: 保持 Zed 账号登录状态')
provides=('zed')
conflicts=('zed' 'zed-i18n' 'zed-i18n-bin' 'zed-globalization')
options=('!strip' '!debug')
# 上游 tag/资产用的是带连字符的原样版本（v3-v1.32.0-pre / zed-1.32.0-pre-1-...），
# 而 pkgver 里连字符必须写成下划线（1.32.0_pre）。用一个内部变量保留原样形式，
# 避免拿 pkgver 拼 URL 在带 -pre 时拼错。更新脚本会同步改这两行。
_zedver=1.31.0
# 文件名随版本变化，用 :: 重命名为固定名，避免 pkgver 改动时 source 名漂移。
source=("zed-v3-${pkgver}.pkg.tar.zst::https://github.com/Become-ILLUSORY/zed-v3-build/releases/download/v3-v${_zedver}/zed-${_zedver}-1-x86_64.pkg.tar.zst")
sha256sums=('SKIP')

package() {
  # 上游产物已经是完整 pacman 包，解开后剔除元数据，
  # 用户区文件原样落地（布局见上方注释）。
  bsdtar -xf "${srcdir}/zed-v3-${pkgver}.pkg.tar.zst" \
    -C "$pkgdir" --exclude '.PKGINFO' --exclude '.MTREE' --exclude '.BUILDINFO'
}