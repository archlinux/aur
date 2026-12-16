# Maintainer: illusory <becomeillusory@gmail.com>
# 自用维护：重打包 SimonAKing/scrcpy-gui（上游预编译 Debian 包 / Electron 应用）。
#   上游 release 资产：
#     Scrcpy.GUI-<ver>-linux-amd64.deb    ← 本包采用（自带 desktop + 多尺寸图标）
#     Scrcpy.GUI-<ver>-linux-x64.tar.gz   ← 无 desktop/图标
#     Scrcpy.GUI-<ver>-linux-x64.pacman   ← 上游自打的 Arch 包
#   deb 布局与上游 pacman 包一致：/opt/Scrcpy GUI/ 是完整 Electron 运行时树，
#   usr/share/{applications,icons} 提供 desktop 项与 hicolor 图标。
#
#   完全自包含：resources/scrcpy/ 里打包了 adb、scrcpy、scrcpy-server 二进制，
#   运行时不需要系统再装 scrcpy / android-tools（避免版本不匹配）。
#
#   本 PKGBUILD 由 bootstrap/scrcpy-gui-private-bin/ 模板渲染；
#   packages/pkg-scrcpy-gui-private-bin.sh 每次更新都从模板整份重写，
#   不依赖 AUR 上的现有内容。
pkgname=scrcpy-gui-private-bin
pkgver=2.5.0
pkgrel=1
pkgdesc='自用维护：scrcpy 的现代桌面 GUI（Android 投屏/控制），上游 SimonAKing/scrcpy-gui'
arch=('x86_64')
url='https://github.com/SimonAKing/scrcpy-gui'
license=('MIT')
# Electron 运行时 NEEDED 的库（readelf 核实）+ adb/scrcpy 用到的 libudev；
# 其余渲染/媒体库（mesa/vulkan/pipewire 等）作 optdepends。
depends=(
  'glibc' 'gcc-libs'
  'gtk3' 'glib2'
  'at-spi2-core'
  'cairo' 'pango' 'dbus' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage'
  'libxext' 'libxfixes' 'libxrandr' 'libxkbcommon' 'expat'
  'nspr' 'nss' 'cups' 'systemd-libs'
)
optdepends=(
  'alsa-lib: 声音输出'
  'mesa: GPU 渲染'
  'vulkan-icd-loader: Vulkan 渲染后端'
  'vulkan-driver: Vulkan 驱动'
  'wayland: 原生 Wayland 显示支持'
  'libappindicator-gtk3: 系统托盘图标'
  'libnotify: 桌面通知'
)
# 与上游同名包、以及常见 AUR 变体互斥：都占用同一套 desktop/图标/app_id。
conflicts=('scrcpy-gui' 'scrcpy-gui-bin' 'scrcpy-gui-bin-microsoft')
# Electron 运行时树里是预编译好的完整 Chromium，不能 strip/debug（会破坏快照）。
options=('!strip' '!debug')

# 不重命名 asset：makepkg 取 URL 末段作文件名，package() 按该名解包。
source=("https://github.com/SimonAKing/scrcpy-gui/releases/download/v${pkgver}/Scrcpy.GUI-${pkgver}-linux-amd64.deb")
sha256sums=('f56c4273a99ef28907d884a4a5b4c1b61e6152e588e65b741f2b2c3bf7c9124e')

package() {
  cd "$srcdir"

  # .deb 是 ar 归档（含 control.tar.* 与 data.tar.*），只要 data。
  rm -rf debroot
  mkdir debroot
  bsdtar -xf "Scrcpy.GUI-${pkgver}-linux-amd64.deb" -C debroot
  local data
  data="$(ls debroot/data.tar.* 2>/dev/null | head -1)"
  bsdtar -xf "$data" -C "$pkgdir"

  # 上游 desktop 的 Exec 绝对路径 /opt/Scrcpy GUI/scrcpy-gui 已可用；
  # 再补一个 /usr/bin 软链，方便终端/`scrcpy-gui` 直接启动。
  # 必须用软链而非复制：主程序 225MB，Electron 会经 /proc/self/exe 解析到
  # 真实路径去找 resources，软链下也能正确定位。
  install -d "$pkgdir/usr/bin"
  ln -s "/opt/Scrcpy GUI/scrcpy-gui" "$pkgdir/usr/bin/scrcpy-gui"

  # chrome-sandbox 默认非 setuid；有用户命名空间的现代内核走 unprivileged
  # sandbox 即可，不需要 setuid。
  chmod 0755 "$pkgdir/opt/Scrcpy GUI/chrome-sandbox"

  # 禁掉 Electron 应用内自更新：从 pacman 装的包应由 pacman 升级，
  # 内置 updater 会往 /opt 写并绕过包管理（升级后状态不一致）。
  rm -f "$pkgdir/opt/Scrcpy GUI/resources/app-update.yml"
}
