# Maintainer: taotieren <admin@taotieren.com>

pkgname=at32-insight-view-bin
pkgver=1.0.00
pkgrel=2
# epoch=1
pkgdesc="面向 AT32 MCU 的在线调试与运行状态监控软件，可以实时查看 MCU 的设备信息、GPIO 引脚状态、外设寄存器以及程序运行过程中全局变量的变化情况"
arch=('x86_64')
url="https://www.arterytek.com/cn/support/tools.jsp"
license=('LicenseRef-scancode-commercial-license')
provides=(at32-insight-view AT32-Insight-View)
conflicts=(at32-insight-view AT32-Insight-View)
replaces=()
depends=(
  bash
  bzip2
  brotli
  dbus
  expat
  fontconfig
  freetype2
  gcc-libs
  glib2
  libglvnd
  libice
  libpng
  libsm
  libusb
  libx11
  libxcb
  libxext
  libxi
  pcre2
  systemd-libs
  util-linux-libs
  zlib
)
makedepends=(
  libarchive
)
optdepends=(
  'artery-isp-console'
  'at-link-console'
  'at32-bootloader-doc'
  'at32-ide'
  'at32-ide-project-generate'
  'at32-new-clock-configuration'
  'at32-work-bench'
  'at32-openocd'
  'jlink-software-and-documentation: Segger JLink software & documentation pack for Linux'
)
backup=()
options=(!strip !emptydirs !staticlibs !debug)
install=${pkgname}.install
_pkg_file_name=AT32_Insight_View_Linux-${arch}_V${pkgver}
source=("${_pkg_file_name}.zip::https://www.arterytek.com/download/Program%20and%20Debug/${_pkg_file_name}.zip")
sha256sums=('18b07083d221dafe4406ad90c895459f9c6bdc2b3871bf6547d88fb829eb732c')
noextract=("${_pkg_file_name}.zip")

package() {
  install -dm0755 "${srcdir}/deb" "${srcdir}/data"

  bsdtar -xf "${srcdir}/${_pkg_file_name}.zip" -C "${srcdir}/"
  bsdtar -xf "${srcdir}/${_pkg_file_name}.deb" -C "${srcdir}/deb"
  bsdtar -xf "${srcdir}/deb/data.tar.xz" -C "${srcdir}/data"

  install -dm0755 "${pkgdir}/opt/artery32"
  _appdir="${pkgdir}/opt/artery32/${pkgname%-bin}"
  mv "${srcdir}/data/usr/local" "${_appdir}"

  # 将 AT32_Insight_View/ 内全部内容平铺到安装根目录（保留 lib*.so 符号链接）
  # 先临时改名，避免二进制 AT32_Insight_View 与同名源目录冲突
  # 平铺后 AT32_Insight_View/platforms 直接成为安装根下的 platforms，二进制与库同层
  mv "${_appdir}/AT32_Insight_View" "${_appdir}/_flat"
  mv "${_appdir}/_flat/"* "${_appdir}/"
  rmdir "${_appdir}/_flat"

  # 二进制内部引用 "../Documents/UM_AT32_Insight_View.pdf"，平铺后该相对路径
  # 指向 /opt/artery32/Documents；建相对符号链接兼容帮助文档调用
  ln -s "${pkgname%-bin}/Documents" "${pkgdir}/opt/artery32/Documents"

  install -Dm0755 /dev/stdin "${pkgdir}/usr/bin/${pkgname%-bin}" <<EOF
#!/bin/bash
APPDIR="/opt/artery32/${pkgname%-bin}"
PLUGINSDIR="/opt/artery32/${pkgname%-bin}/platforms"
cd "\${APPDIR}"
export QT_QPA_PLATFORM_PLUGIN_PATH="\${PLUGINSDIR}"
export LD_LIBRARY_PATH="\${APPDIR}:\${PLUGINSDIR}\${LD_LIBRARY_PATH:+:\${LD_LIBRARY_PATH}}"
exec "\${APPDIR}/AT32_Insight_View" "\$@"
EOF

  install -Dm0644 "${srcdir}/data/usr/share/icons/AT32_Insight_View/ArteryIcon.ico" \
    "${pkgdir}/usr/share/pixmaps/${pkgname%-bin}.ico"

  install -dm0755 "${pkgdir}/usr/share/doc/${pkgname%-bin}"
  install -Dm0644 "${pkgdir}"/opt/artery32/${pkgname%-bin}/Documents/UM_AT32_Insight_View*.pdf "${pkgdir}/usr/share/doc/${pkgname%-bin}/"
  install -Dm0644 "${srcdir}/RH_AT32_Insight_View.pdf" "${pkgdir}/usr/share/doc/${pkgname%-bin}/"

  install -Dm0644 "${srcdir}/data/etc/udev/rules.d/99-atlink.rules" \
    "${pkgdir}/usr/lib/udev/rules.d/99-atlink-${pkgname%-bin}.rules"

  install -Dm0644 /dev/stdin "${pkgdir}/usr/share/metainfo/com.arterytek.at32-insight-view.metainfo.xml" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<component type="desktop-application">
  <id>com.arterytek.at32-insight-view</id>

  <name>AT32 Insight View</name>
  <summary>面向 AT32 MCU 的在线调试与运行状态监控软件</summary>

  <metadata_license>MIT</metadata_license>
  <project_license>LicenseRef-scancode-commercial-license</project_license>

  <description>
    <p>
      AT32 Insight View 可以实时查看 AT32 MCU 的设备信息、GPIO 引脚状态、外设寄存器以及程序运行过程中全局变量的变化情况。
    </p>
  </description>

  <launchable type="desktop-id">com.arterytek.at32-insight-view.desktop</launchable>
</component>
EOF

  install -Dm0644 /dev/stdin "${pkgdir}/usr/share/applications/com.arterytek.at32-insight-view.desktop" <<EOF
[Desktop Entry]
Version=1.0
Type=Application

Name=AT32 Insight View
GenericName=AT32 MCU Online Debug and Status Monitor
Comment=面向 AT32 MCU 的在线调试与运行状态监控软件
Categories=Development;Electronics;

Icon=${pkgname%-bin}
Exec=${pkgname%-bin}
Terminal=false
StartupNotify=true
EOF

  find "${pkgdir}" -type f -exec chmod 0644 {} +
  find "${pkgdir}" -type d -exec chmod 0755 {} +
  chmod 0755 "${pkgdir}/usr/bin/${pkgname%-bin}"
  find "${pkgdir}/opt/artery32/${pkgname%-bin}" -maxdepth 1 -type f -name 'lib*.so*' -exec chmod 0755 {} +
  chmod 0755 \
    "${pkgdir}/opt/artery32/${pkgname%-bin}/AT32_Insight_View" \
    "${pkgdir}/opt/artery32/${pkgname%-bin}/AT32_Insight_View.sh" \
    "${pkgdir}/opt/artery32/${pkgname%-bin}/platforms/libqxcb.so"

  chown -R root:root "${pkgdir}/"
}
