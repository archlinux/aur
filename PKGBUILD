# Maintainer: yjun <jerrysteve1101 at gmail dot com>
# Maintainer: witt <1989161762 at qq dot com>

pkgname=todesk-bin
_pkgname=${pkgname%-bin}
_binaryname=ToDesk
pkgver=5.2.5.0
pkgrel=1
pkgdesc="Remote control and team work"
arch=('x86_64' 'aarch64')
url="https://www.todesk.com/"
license=('LicenseRef-proprietary')
depends=('gtk3'
         'libappindicator-gtk3'
         'noto-fonts-cjk'
         # ToDesk 与 libzrtc.so 直接 NEEDED nss / libpulse，包内未提供兜底
         'nss'
         'libpulse'
         # aarch64 自 5.2.5.0 起 ToDesk / ToDesk_Service / ToDesk_Session 直接 NEEDED
         # libwayland-client.so.0（包内无兜底，x86_64 未 NEEDED）
         'wayland')
makedepends=('wget' 'tar')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
# !strip: strip could generate error.
# ---> 
# strip: error: the input file './opt/todesk/bin/todesk' has no sections
# strip: error: the input file './opt/todesk/bin/todeskd' has no sections
#
# emptydirs: leave /opt/todesk/config empty dir
options=('!strip' 'emptydirs')
DLAGENTS=("https::/usr/bin/wget -U 'Mozilla' -O %o %u")
install="${_pkgname}.install"
source=('license.html')
source_x86_64=("https://dl.todesk.com/linux/${_pkgname}-v${pkgver}-amd64.deb")
source_aarch64=("https://dl.todesk.com/linux/${_pkgname}-v${pkgver}-arm64.deb")
# 不提供 armv7h：上游 armv7l 只有 2022-10-09 的 4.1.0 一个版本
# （todesk_4.1.0_armv7l.deb，注意是下划线命名，与 amd64/arm64 的 todesk-v<ver>-<arch>.deb 不同），
# 该包早已无法使用，更新版本一律 404，故 arch 中不含 armv7h
sha256sums=('402b2db2586c723af990beb0f96249b9680880f4f30e58a7cbe7cbd20b979a0b')
sha256sums_x86_64=('4c3e81dec6c441ef7da5178a5a9d16b6e90067d36b55789b08b748b8fcd429b6')
sha256sums_aarch64=('3d342908fe93cbbacc7f0b8d8e584f4cf662161a60bae18314e855d88c0cdc9e')

_install() {
  find ${@: 2} -type f -exec install -Dm$1 {} ${pkgdir}/{} \;
}

build() {
  mkdir -p "${srcdir}/build"

  # 4.9.7.0 起上游把 data.tar.zst 换成了 data.tar.xz，这里不再写死压缩格式
  local _data
  for _data in "${srcdir}"/data.tar.*; do
    tar -xf "${_data}" -C "${srcdir}/build"
  done
}

package() {
  cd ${srcdir}/build/

  # binary wrapper
  # 上游 deb 自带的 wrapper 写死 GDK_BACKEND=x11。Wayland 会话下 ToDesk（GTK3）走 XWayland 时，
  # 主界面元素状态变化（按钮背景变色等）会白闪 —— KWin 6.8 + Intel 核显的合成路径会贴出
  # 尚未绘制完成的 buffer。改成运行时判断：Wayland 会话走原生 Wayland，X11 会话保持上游默认。
  install -dm755 "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/${_pkgname}" <<'WRAPPER_EOF'
#!/bin/bash
# ToDesk 启动器：按当前会话类型选择 GDK 后端
#   wayland -> 原生 Wayland，绕开 XWayland 合成导致的主界面闪烁
#   x11     -> 保持上游默认行为
export TODESK_PACK_NAME=todesk
export LIBVA_DRIVER_NAME=iHD
export LIBVA_DRIVERS_PATH=/opt/todesk/bin

case "${XDG_SESSION_TYPE:-}" in
  wayland) _gdk_backend=wayland ;;
  x11)     _gdk_backend=x11 ;;
  *) if [ -n "${WAYLAND_DISPLAY:-}" ]; then _gdk_backend=wayland
     else _gdk_backend=x11; fi ;;
esac
export GDK_BACKEND="${_gdk_backend}"
unset _gdk_backend

exec /opt/todesk/bin/ToDesk "$@"
WRAPPER_EOF
  chmod 755 "${pkgdir}/usr/bin/${_pkgname}"

  # binary & scripts
  install -Dm755 opt/${_pkgname}/bin/${_binaryname}{,_Service,_Session} -t ${pkgdir}/opt/${_pkgname}/bin
  install -Dm755 opt/${_pkgname}/bin/CrashReport -t ${pkgdir}/opt/${_pkgname}/bin

  # lib
  # bundled libaray for hardware video encode
  cp -a opt/${_pkgname}/bin/*.so* ${pkgdir}/opt/${_pkgname}/bin/
  # _install 644 opt/${_pkgname}/bin -name libzrtc.so

  # 上游新增 opt/todesk/lib：系统缺失时提供 xcb / pipewire 兜底库，
  # 由 todesk.install 在 post_install 里按需软链到 bin/（RPATH=$ORIGIN）
  # （x86_64 自 4.9.8.1、aarch64 自 5.2.4.0 起提供）
  cp -a opt/${_pkgname}/lib ${pkgdir}/opt/${_pkgname}/

  # icon
  # find opt/${_pkgname}/res -maxdepth 1 -type f -exec install -Dm644 {} ${pkgdir}/{} \;
  _install 644 opt/${_pkgname}/res -maxdepth 1

  # config 
  # empty dir
  install -dm755 ${pkgdir}/opt/${_pkgname}/config

  # desktop entry 
  install -Dm644 usr/share/applications/${_pkgname}.desktop -t ${pkgdir}/usr/share/applications
  # Exec 指向 wrapper（用绝对路径，避免被用户级 PATH 劫持）；
  # 上游写死的 GDK_BACKEND=x11 与环境变量前缀一并去掉，改由 wrapper 按会话类型判断。
  sed -i 's|^Exec=.*|Exec=/usr/bin/todesk|' "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  # systemd service
  install -Dm644 etc/systemd/system/${_pkgname}d.service -t ${pkgdir}/usr/lib/systemd/system 

  # icon
  # find usr/share/icons -type f -exec install -Dm644 {} ${pkgdir}/{} \;
  _install 644 usr/share/icons

  # license
  install -Dm644 ${srcdir}/license.html -t ${pkgdir}/usr/share/licenses/${pkgname}/
}
# vim: set sw=2 ts=2 et:
