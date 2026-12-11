# Maintainer: illusory <becomeillusory@gmail.com>
# 自用维护：重打包 LI-NA/zed-i18n 的 Zed 多语言版（上游 Debian 包）。
#   上游布局（usr/lib/zed-i18n/ 下是完整自包含树）：
#     bin/zed             <- CLI，按 ../libexec/zed-editor 定位主程序
#     libexec/zed-editor  <- GUI 主程序（RPATH $ORIGIN/../lib:/usr/lib/x86_64-linux-gnu）
#     lib/*.so            <- Ubuntu 构建随包的 9 个库，见 package() 说明，不装
#     share/...           <- desktop / 图标 / licenses
#   usr/bin/zed-i18n 是上游给 dpkg 用的启动脚本（拦 --uninstall、禁应用内更新）。
#   本包把它改名 zedg；提示信息改写成 Arch 的说法。
#
#   与官方 extra/zed 可共存：命令名 zedg（官方是 zeditor）、app_id
#   dev.zed-i18n.Zed（官方是 dev.zed.Zed）、数据在 /usr/lib/zed-i18n（官方是
#   /usr/lib/zed）。两边文件零重叠，故不 conflicts 官方 zed。只冲突同样占用
#   /usr/bin/zedg 或 /usr/lib/zed-i18n 的包。
#
# 本 PKGBUILD 由 bootstrap/zed-private-bin/ 模板渲染；packages/pkg-zed-private-bin.sh
# 每次更新都从模板整份重写，不依赖 AUR 上的现有内容。
pkgname=zed-private-bin
pkgver=1.32.0+i18n.1
pkgrel=1
pkgdesc='自用维护：Zed 编辑器多语言版（LI-NA/zed-i18n 预编译 Debian 包重打包）'
arch=('x86_64')
url='https://github.com/LI-NA/zed-i18n'
# 与官方 extra/zed 的 license 三元组一致：同一套源码（GPL-3.0 / AGPL-3.0 / Apache-2.0）。
license=('GPL-3.0-or-later' 'AGPL-3.0-or-later' 'Apache-2.0')
# 依赖表对齐官方 extra/zed（这是同一个二进制的权威依赖集）：
#   libgcc/libstdc++  -> libgcc_s.so.1 / libstdc++.so.6（二进制 NEEDED）
#   libglib2/glib2    -> libgio/libglib/libgobject（NEEDED）
#   libx11            -> libX11-xcb.so.1；libxcb -> libxcb.so.1 / libxcb-xkb.so.1
#   libxkbcommon*     -> 键盘映射
#   alsa-lib          -> libasound.so.2
#   vulkan-driver/icd -> wgpu 渲染；vulkan-tools 提供 vulkaninfo（GPU 诊断用）
#   nodejs+npm        -> 扩展 / LSP 安装
#   wayland           -> wgpu 的 libwayland-client（dlopen）
depends=(
  'alsa-lib' 'curl' 'fontconfig' 'git' 'glib2' 'glibc'
  'libgcc' 'libstdc++'
  'libx11' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
  'nodejs>=18' 'npm'
  'sqlite' 'vulkan-driver' 'vulkan-icd-loader' 'vulkan-tools'
  'wayland' 'zstd'
)
optdepends=('org.freedesktop.secrets: 保持 Zed 账号登录状态')
# 命令名 zedg（不占用 /usr/bin/zed，那是 zfs-utils）。
provides=('zedg')
# 只冲突真正共享文件的包：/usr/bin/zedg 或 /usr/lib/zed-i18n/**。
# zedg / zed-globalization 装同一个 zedg 主程序；zed-i18n / zed-i18n-bin 装同一个
# /usr/lib/zed-i18n 树 + 同名 desktop/图标。官方 zed 系不在此列（可共存）。
conflicts=('zedg' 'zed-globalization' 'zed-i18n' 'zed-i18n-bin')
options=('!debug' '!strip')

# 上游 tag 形如 v1.31.0-i18n.1，pkgver 用 deb control 的 1.31.0+i18n.1 写法。
_tag="v${pkgver/+i18n./-i18n.}"
# 不重命名 asset：makepkg 会用 URL 末段作为文件名，package() 里按该名解包。
source=("https://github.com/LI-NA/zed-i18n/releases/download/${_tag}/zed-i18n-linux-x86_64.deb")
sha256sums=('9d21725fa6b7cc03116d0c2af785913efefe49a0c152f67a3cbace95912adb8c')

package() {
  cd "$srcdir"

  # .deb 是 ar 归档，内含 control.tar.gz 与 data.tar.xz；只要 data。
  rm -rf debroot
  mkdir debroot
  bsdtar -xf zed-i18n-linux-x86_64.deb -C debroot
  bsdtar -xf debroot/data.tar.xz -C "$pkgdir"

  # 不装随包的 9 个共享库（libX11-xcb / libxcb / libxkbcommon / libstdc++ 等）。
  # 全部在官方仓库有对应包，二进制只要求 GLIBC <= 2.30、GLIBCXX <= 3.4.29。
  # 而且随包的 libxkbcommon 是对着旧 X11 协议头编的，缺 dead_hamza keysym，
  # 解析系统 Compose 文件会失败 —— 装上反而添乱。
  rm -rf "$pkgdir/usr/lib/zed-i18n/lib"

  # 启动脚本改名为 zedg，并把 dpkg 语境的三处文案改成 Arch 语境。
  # --uninstall 必须在 exec 之前拦掉：上游 CLI 里带着 zed.dev 的 install.sh
  # 卸载器，从包管理器装的它会去删官方安装与共享数据库，而不是删本包。
  mv "$pkgdir/usr/bin/zed-i18n" "$pkgdir/usr/bin/zedg"
  sed -i \
    -e 's|Remove it with: sudo apt remove zed-i18n|用 sudo pacman -R zed-private-bin 移除|' \
    -e 's|This Zed i18n build was installed as a Debian package\.|本 Zed i18n 构建由 Arch 软件包安装。|' \
    -e 's|Zed i18n was installed as a Debian package\. Download the latest package from https://github.com/LI-NA/zed-i18n/releases/latest to update\.|本 Zed i18n 构建由 Arch 软件包安装，请用 pacman -Syu 或 AUR 助手升级。|' \
    "$pkgdir/usr/bin/zedg"

  # 桌面项的命令名跟着改成 zedg；图标名保持 zed-i18n，窗口 app_id 是
  # dev.zed-i18n.Zed，desktop 文件名与它一致才能正确关联图标。
  sed -i \
    -e 's|^Exec=zed-i18n|Exec=zedg|' \
    -e 's|^TryExec=zed-i18n|TryExec=zedg|' \
    "$pkgdir/usr/share/applications/dev.zed-i18n.Zed.desktop"
}