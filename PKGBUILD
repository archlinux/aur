# Maintainer: illusory <becomeillusory@gmail.com>
# 自用维护：重打包 concord-net/FlClash（上游预编译 Debian 包）。
#   上游 release 资产：
#     FlClash-<ver>-linux-amd64.deb     ← 本包采用
#     FlClash-<ver>-linux-amd64.rpm
#     FlClash-<ver>-linux-amd64.AppImage
#     FlClash-<ver>-SHA256SUMS
#   deb 布局：
#     /opt/FlClash/       完整运行时树（FlClash 启动器 + FlClashCore 内核 +
#                         FlClashHelperService + lib/ + data/ + manifest.json）
#     /usr/share/applications/FlClash.desktop
#     /usr/share/icons/hicolor/{128x128,256x256}/apps/FlClash.png
#     上游 postinst 建 /usr/bin/FlClash -> /opt/FlClash/FlClash，本包在 package() 补。
#
#   TUN 模式需要 FlClashHelperService 以 root 运行内核：应用首次启用 TUN 时经 pkexec
#   （或 sudo）执行 `FlClashHelperService install`，把单元写到
#   /etc/systemd/system/flclash-helper.service 并 enable --now。helper 会自检：
#   /opt/FlClash 与 helper 必须属 root 且组/其他不可写，且 FlClashCore 的 sha256 必须
#   与 manifest.json 一致——所以必须保留上游 /opt 布局，且禁止 strip。
#
#   本 PKGBUILD 由 bootstrap/flclash-private-bin/ 模板渲染；
#   packages/pkg-flclash-private-bin.sh 每次更新都从模板整份重写，不依赖 AUR 上的现有内容。
pkgname=flclash-private-bin
pkgver=0.9.6
pkgrel=1
pkgdesc='自用维护：FlClash 代理客户端（concord-net/FlClash 预编译 Debian 包重打包）'
arch=('x86_64')
url='https://github.com/concord-net/FlClash'
license=('GPL-3.0-only')
# 按包内 ELF 的 NEEDED 核实：
#   gtk3 -> libgtk-3/libgdk-3；pango -> libpango*/libpangocairo；harfbuzz；
#   at-spi2-core -> libatk-1.0；cairo；gdk-pixbuf2；glib2 -> libglib/libgio/libgobject；
#   libepoxy/wayland/fontconfig 由 libflutter_linux_gtk.so 直接链接；libx11 由 FlClash 链接。
#   libsecret 对齐上游 deb 的 Depends: libsecret-1-0。
depends=(
  'glibc' 'gcc-libs'
  'gtk3' 'pango' 'harfbuzz' 'at-spi2-core' 'cairo' 'gdk-pixbuf2' 'glib2'
  'libx11' 'libepoxy' 'wayland' 'fontconfig'
  'libsecret'
)
optdepends=(
  'polkit: 启用 TUN 模式时用 pkexec 提权（缺失时回退 sudo）'
)
provides=("flclash=$pkgver")
# 与同上游的包互斥：都占用 app_id com.follow.clash、URL scheme 与 flclash-helper 单元。
# myflavor fork 的 flclash-myflavor-bin 文件路径不重叠，但 application-id 同为
# com.follow.clash，数据目录都落在 ~/.local/share/com.follow.clash（schema 未必兼容）。
conflicts=('flclash' 'flclash-bin' 'flclash-oixcloud' 'flclash-appimage-bin'
           'flclash-myflavor-bin' 'flclash-myflavor')
# manifest.json 锁了 FlClashCore 的 sha256，helper 启动内核前会校验；strip 会改写它。
options=('!strip' '!debug')

# 上游 tag 原样（v0.9.6；重建 tag 如 v0.9.6+1），资产名里 + 记作 .。
_tag='v0.9.6'
_assetver='0.9.6'
source=("https://github.com/concord-net/FlClash/releases/download/${_tag}/FlClash-${_assetver}-linux-amd64.deb")
sha256sums=('e5ebe87a9132f01922796ca0c36bebc8f57a669e66c853ec2e5e50afaceed239')
# helper 在用户首次启用 TUN 时写入的 systemd 单元不在包内，卸载时清理。
install=flclash-private-bin.install

package() {
  cd "$srcdir"

  # .deb 是 ar 归档（control.tar.xz + data.tar.xz），只要 data。
  rm -rf debroot
  mkdir debroot
  bsdtar -xf "FlClash-${_assetver}-linux-amd64.deb" -C debroot
  local data
  data="$(ls debroot/data.tar.* 2>/dev/null | head -1)"
  bsdtar -xf "$data" -C "$pkgdir"

  # 上游 postinst 只是建这个软链；pacman 不跑 dpkg 的 postinst，在包里直接装。
  # 必须用软链：FlClash 经 /proc/self/exe 定位 /opt/FlClash 下的内核、helper 和 data。
  install -d "$pkgdir/usr/bin"
  ln -s /opt/FlClash/FlClash "$pkgdir/usr/bin/FlClash"

  # libdartjni.so 是 Android/JNI 的 Flutter FFI 产物，NEEDED libjvm.so（JDK），
  # Linux 桌面端不会加载（NativeAssetsManifest 只列 librust_api.so 与 libsqlite3.so）。
  # 留着会在依赖检查里逼出一个无意义的 JDK 依赖。
  rm -f "$pkgdir/opt/FlClash/lib/libdartjni.so"
}
