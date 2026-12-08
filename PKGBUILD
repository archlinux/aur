# Maintainer: illusory <becomeillusory@gmail.com>
# 自用维护：重打包 x6nux-oss/zed-globalization 的 Zed 汉化版（上游 tar.gz）。
#   上游 tar.gz 布局：
#     usr/bin/zedg            <- 333MB GUI 主程序
#     usr/libexec/zedg        <- CLI（按 ../libexec/zed-editor 定位主程序）
#     usr/lib/zedg/libgit2.so.1.1.0  <- Ubuntu 构建残留，见 package() 说明，不装
#     usr/bin/zed -> zedg     <- 生态兼容软链，会与官方 zed / zfs-utils 冲突，不装
#     usr/bin/zedg-activate   <- 手动安装用的注册脚本
#   安装时把 GUI 主程序放到 /usr/libexec/zed-editor，CLI 放 /usr/bin/zedg。
#   桌面上只提供 zedg，不占用 /usr/bin/zed，故不与官方 extra/zed 发生文件冲突。
#   AUR 上 zedg / zed-globalization 两个同名包指向旧仓库且文件重叠，显式 conflicts。
pkgname=zed-private-bin
pkgver=1.31.0
pkgrel=1
pkgdesc='自用维护：Zed 编辑器汉化版（x6nux-oss/zed-globalization 预编译二进制重打包）'
arch=('x86_64')
url='https://github.com/x6nux-oss/zed-globalization'
license=('AGPL-3.0-or-later' 'Apache-2.0' 'GPL-3.0-or-later')
depends=(
  'alsa-lib' 'curl' 'fontconfig' 'git' 'glib2' 'glibc' 'gcc-libs'
  'libx11' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
  'nodejs' 'sqlite' 'vulkan-icd-loader' 'wayland' 'zstd'
)
optdepends=('org.freedesktop.secrets: 保持 Zed 账号登录状态')
provides=('zedg')
conflicts=('zedg' 'zed-globalization')
options=('!strip' '!debug')
# 文件名随版本变化，用 :: 重命名为固定名，避免 pkgver 改动时 source 名漂移。
source=("zedg-zh-cn-linux-x86_64.tar.gz::https://github.com/x6nux-oss/zed-globalization/releases/download/v${pkgver}/zedg-zh-cn-linux-x86_64-v${pkgver}.tar.gz")
sha256sums=('2402a5c9678a9643d860aabe8e3a6249490fbc75cb88967d37daca41c40bca4d')

package() {
  local _src="${srcdir}/usr"

  # GUI 主程序。上游 RPATH 是 $ORIGIN/../lib/zedg（原本对应 usr/bin 下的位置），
  # 放到 /usr/libexec 后指向 /usr/libexec/../lib/zedg = /usr/lib/zedg，仍然成立。
  install -Dm755 "${_src}/bin/zedg" "${pkgdir}/usr/libexec/zed-editor"

  # CLI：上游 libexec/zedg 会按 ../libexec/zed-editor 定位主程序，放 /usr/bin 后
  # 父目录是 /usr，同样解析到 /usr/libexec/zed-editor（已实测可启动）。
  install -Dm755 "${_src}/libexec/zedg" "${pkgdir}/usr/bin/zedg"

  # 不装 libgit2.so.1.1.0：两个二进制的动态段都没有它，二进制里也搜不到
  # "libgit2" 字面量（不可能是 dlopen），是上游 Ubuntu 构建的残留。它自身
  # NEEDED libmbedtls.so.14 / libpcre.so.3 等 Ubuntu 版本库，Arch 上不存在，
  # 装上只会是个加载即失败的坏库，并让 check-install-deps 报假 MISSING。

  # 生态兼容注册脚本（写 ~/.local/bin/zed，可选）
  install -Dm755 "${_src}/bin/zedg-activate" "${pkgdir}/usr/bin/zedg-activate"

  install -Dm644 "${_src}/share/icons/hicolor/512x512/apps/zedg.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/zedg.png"
  install -Dm644 "${_src}/share/icons/hicolor/1024x1024/apps/zedg.png" \
    "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/zedg.png"

  # 桌面项：文件名保持 zedg.desktop（不与官方 zed 的 dev.zed.Zed.desktop 冲突），
  # 补上 inode/directory 让文件管理器里的“用…打开目录”生效。
  install -Dm644 "${_src}/share/applications/zedg.desktop" \
    "${pkgdir}/usr/share/applications/zedg.desktop"
  sed -i -e 's|^Exec=.*|Exec=zedg %F|' \
         -e 's|^TryExec=.*|TryExec=zedg|' \
         -e 's|^MimeType=text/plain;$|MimeType=text/plain;inode/directory;|' \
    "${pkgdir}/usr/share/applications/zedg.desktop"
}