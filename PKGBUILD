# Maintainer: illusory <becomeillusory@gmail.com>
# 自用维护：重打包 myflv/Clash-X（基于 Mihomo 的跨平台代理客户端）预编译 Linux 包。
#   上游 release 资产：
#     Clash-X-<ver>-linux-amd64.tar.gz        ← 本包采用
#     Clash-X-<ver>-linux-arm64.tar.gz
#     Clash-X-<ver>-web-linux-{amd64,arm64}.tar.gz
#     Clash-X-<ver>-{android-arm64-v8a.apk,macos-*.{dmg,zip},windows-amd64.zip}
#     SHA256SUMS.txt
#   tar 内是 Flutter Linux bundle（顶层目录 Clash-X-linux-amd64/）：
#     clashx         启动器（Flutter GTK runner）
#     clashx-core    Mihomo 内核（Go 静态二进制）
#     data/ lib/     Flutter 资源与库（按 /proc/self/exe 定位，须与可执行文件同树）
#     licenses/ LICENSE THIRD_PARTY_NOTICES.md
#   上游 tar 不含 .desktop 与 hicolor 图标，由本 PKGBUILD 补（图标取包内
#   data/flutter_assets/assets/icon/clashx.png，512x512）。
#
#   整树装到 /opt/clash-x/ 并在 /usr/bin/clashx 建软链：Flutter 引擎与
#   findCoreBinary() 都以解析软链后的可执行文件目录（/opt/clash-x）为基准
#   找 data/、lib/ 与同目录的 clashx-core。
#
#   虚拟网卡（TUN）模式：应用用 pkexec 提权启动 clashx-core（Linux 无 helper
#   服务），需 polkit（见 optdepends）。数据目录是
#   ~/.local/share/com.clashx.app/ClashX（提权内核用其下 core-elevated）。
#
#   本 PKGBUILD 由 bootstrap/clash-x-private-bin/ 模板渲染；
#   packages/pkg-clash-x-private-bin.sh 每次更新都从模板整份重写，不依赖 AUR 上的现有内容。
pkgname=clash-x-private-bin
pkgver=0.8.16
pkgrel=1
pkgdesc='自用维护：Clash-X 代理客户端（基于 Mihomo，myflv/Clash-X 预编译 Linux 包重打包）'
arch=('x86_64')
url='https://github.com/myflv/Clash-X'
license=('GPL-3.0-only')
# 按包内 ELF 的 NEEDED 核实：
#   clashx / libflutter_linux_gtk -> gtk3 pango harfbuzz at-spi2-core cairo
#     gdk-pixbuf2 glib2 libepoxy fontconfig（glibc/gcc-libs）
#   libtray_manager_plugin -> libayatana-appindicator，且直接 NEEDED
#     libayatana-indicator3.so.7 / libayatana-ido3-0.4.so.0 /
#     libdbusmenu-glib.so.4 —— libayatana-appindicator 0.6 起不再传递依赖
#     libayatana-indicator，必须显式列出。
#   gsettings 命令（GNOME 系统代理）由 glib2 提供。
depends=(
  'glibc' 'gcc-libs'
  'gtk3' 'pango' 'harfbuzz' 'at-spi2-core' 'cairo' 'gdk-pixbuf2' 'glib2'
  'libx11' 'libepoxy' 'wayland' 'fontconfig'
  'libayatana-appindicator' 'libayatana-indicator' 'ayatana-ido' 'libdbusmenu-glib'
)
optdepends=('polkit: 开启虚拟网卡 (TUN) 模式时用 pkexec 提权')
provides=("clash-x=$pkgver")
conflicts=('clash-x' 'clash-x-bin' 'clashx' 'clashx-bin')
# libapp.so 是 Dart AOT snapshot，strip 会破坏；clashx-core 本身已 stripped。
options=('!strip' '!debug')

# 上游 tag 原样（v0.8.16）；资产名里的版本号 = tag 去掉 v（不含 pubspec 的 +build 号）。
_tag='v0.8.16'
_assetver='0.8.16'
source=("https://github.com/myflv/Clash-X/releases/download/${_tag}/Clash-X-${_assetver}-linux-amd64.tar.gz")
sha256sums=('5629977e1fb896c2bb677fbf6664b2347768b2bffd7e0d6d4ee27833ccf82eb9')

package() {
  cd "$srcdir"

  install -d "$pkgdir/opt/clash-x"
  cp -a "Clash-X-linux-amd64/." "$pkgdir/opt/clash-x/"

  # libdartjni.so 是 Android/JNI 的 Flutter FFI 产物，NEEDED libjvm.so（JDK），
  # Linux 桌面端不会加载（包内 NativeAssetsManifest 为空）。
  rm -f "$pkgdir/opt/clash-x/lib/libdartjni.so"

  # 软链经 /proc/self/exe 解析后落在 /opt/clash-x，data/、lib/ 与 clashx-core
  # 都在同一目录树内，Flutter 引擎与 findCoreBinary() 才能定位到。
  install -d "$pkgdir/usr/bin"
  ln -s /opt/clash-x/clashx "$pkgdir/usr/bin/clashx"

  # 上游 tar 不带桌面集成：desktop 文件名取 GApplication application-id
  # （com.clashx.app），Wayland 下窗口才能关联到图标与桌面项。
  install -Dm644 "Clash-X-linux-amd64/data/flutter_assets/assets/icon/clashx.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/clashx.png"
  install -d "$pkgdir/usr/share/applications"
  cat > "$pkgdir/usr/share/applications/com.clashx.app.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=Clash-X
Comment=基于 Mihomo 的代理客户端
Exec=clashx
Icon=clashx
Terminal=false
Categories=Network;
StartupWMClass=com.clashx.app
DESKTOP
}
