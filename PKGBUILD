# Maintainer: illusory <becomeillusory@gmail.com>
# 自用维护：重打包 LI-NA/zed-i18n 的 Zed 多语言版（上游 Debian 包）。
#   上游布局（usr/lib/zed-i18n/ 下是完整自包含树）：
#     bin/zed             <- CLI，按 ../libexec/zed-editor 定位主程序
#     libexec/zed-editor  <- GUI 主程序（RPATH $ORIGIN/../lib:/usr/lib/x86_64-linux-gnu）
#     lib/*.so            <- Ubuntu 构建随包的 9 个库，见 package() 说明，不装
#     share/...           <- desktop / 图标 / licenses
#   usr/bin/zed-i18n 是上游给 dpkg 用的启动脚本（拦 --uninstall、禁应用内更新）。
#   本包把它改名 zedg，延续旧版命令名；提示信息改写成 Arch 的说法。
#   桌面项只注册 zedg，不占用 /usr/bin/zed（属 zfs-utils），故不与 extra/zed 冲突。
#
# 本 PKGBUILD 由 bootstrap/zed-private-bin/ 模板渲染；packages/pkg-zed-private-bin.sh
# 每次更新都从模板整份重写，不依赖 AUR 上的现有内容。
pkgname=zed-private-bin
pkgver=1.31.0+i18n.1
pkgrel=1
pkgdesc='自用维护：Zed 编辑器多语言版（LI-NA/zed-i18n 预编译 Debian 包重打包）'
arch=('x86_64')
url='https://github.com/LI-NA/zed-i18n'
license=('GPL-3.0-or-later')
depends=(
  'alsa-lib' 'curl' 'fontconfig' 'git' 'glib2' 'glibc' 'gcc-libs'
  'libx11' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
  'nodejs' 'sqlite' 'vulkan-icd-loader' 'wayland' 'zstd'
)
optdepends=('org.freedesktop.secrets: 保持 Zed 账号登录状态')
provides=("zed=${pkgver%%+*}" 'zed-i18n')
# 上游 deb 与本包装的是同一个编辑器，只能装一个；zedg / zed-globalization 装的是
# 同一个 GUI 主程序，文件重叠，显式排除。
conflicts=(
  'zed' 'zed-bin' 'zed-git' 'zed-preview-bin' 'zed-i18n' 'zed-i18n-bin'
  'zedg' 'zed-globalization'
)
options=('!debug' '!strip')

# 上游 tag 形如 v1.31.0-i18n.1，而 pkgver 用 deb control 的 Version 写法
# 1.31.0+i18n.1 —— 与 AUR 上同类包的版本格式保持一致，便于版本比较。
_tag="v${pkgver/+i18n./-i18n.}"
source=("zed-i18n-linux-x86_64.deb::https://github.com/LI-NA/zed-i18n/releases/download/${_tag}/zed-i18n-linux-x86_64.deb")
sha256sums=('b6ef7576f07964a6875b5042c9b6566e2c4c9c76e5a1a27a1679fa0d836ca9ca')

package() {
  cd "$srcdir"
  local _root="$pkgdir/usr/lib/zed-i18n"

  # .deb 是 ar 归档，内含 control.tar.gz 与 data.tar.xz；只要 data。
  rm -rf debroot
  mkdir debroot
  bsdtar -xf "${pkgname}-${pkgver}.deb" -C debroot
  bsdtar -xf debroot/data.tar.xz -C "$pkgdir"

  # 不装随包的 9 个共享库（libX11-xcb / libxcb / libxkbcommon / libstdc++ 等）。
  # 全部在官方仓库有对应包，二进制只要求 GLIBC <= 2.30、GLIBCXX <= 3.4.29。
  # 而且随包的 libxkbcommon 是对着旧 X11 协议头编的，缺 dead_hamza keysym，
  # 解析系统 Compose 文件会失败 —— 装上反而添乱。
  rm -rf "$_root/lib"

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