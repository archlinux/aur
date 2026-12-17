#  Maintainer: Radim Vančo (FoxKyong) <radim.vanco@jifox.cz>
#  Contributor: Alper Şal <alper@sal.web.tr>

_pkgname=nperf-gui
pkgname=nperf-gui-appimage
pkgver=3.0.3
pkgrel=2
pkgdesc="Nperf wide-area network speed test application."
arch=('x86_64')
url="https://www.nperf.com/"
license=('LicenseRef-nPerf')
depends=('fuse3')
optdepends=('xorg-xwayland: required in Wayland sessions')
provides=('nperf-gui')
_filename="nPerf-${pkgver}-${arch}.AppImage"
source=("https://repo.nperf.com/linux/nperf/nPerf-${pkgver}-${arch}.AppImage")
sha256sums=('67f47e0b7c04310f3e8eef39893d839e6484cb4c6598044affc8fd3f0a202ac7')
options=('!strip' '!debug')
prepare() 
{
  cd "${srcdir}"
  chmod +x ${_filename}
  eval ./${_filename} --appimage-extract "*/*/*/*/*x*/apps/*.png"
  eval ./${_filename} --appimage-extract "*/*/applications/*.desktop"
}

package() 
{
  # Install AppImage
  install -Dm755 "${srcdir}/${_filename}" "${pkgdir}/opt/appimages/${_filename}"

  # Install Exec Script
  # 3.0.3 added a native Wayland plugin that can abort at startup: force X11
  ExecScript="#!/bin/sh\nexport QT_QPA_PLATFORM=xcb\nexec /opt/appimages/${_filename} \"\$@\""
  install -dm755 "${pkgdir}/usr/bin"
  echo -e $ExecScript > "${pkgdir}/usr/bin/${_pkgname}"
  chmod 755 "${pkgdir}/usr/bin/${_pkgname}"

  # Desktop integration: 3.0 ships a generic Exec=nperf / Icon=icon entry
  install -Dm644 "${srcdir}/squashfs-root/usr/share/icons/hicolor/256x256/apps/icon.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"
  install -Dm644 "${srcdir}/squashfs-root/usr/share/applications/com.nperf.nPerf.desktop" \
    "${pkgdir}/usr/share/applications/com.nperf.nPerf.desktop"
  sed -i -e "s/^Exec=.*/Exec=${_pkgname}/" -e "s/^Icon=.*/Icon=${_pkgname}/" \
    "${pkgdir}/usr/share/applications/com.nperf.nPerf.desktop"
}