# Maintainer: bemug <mugnier dot benjamin at gmail dot com>

pkgname=dolphin-emu-appimage
pkgver=2609b
pkgrel=3
pkgdesc="A Gamecube and Wii emulator - AppImage version"
arch=('x86_64')
url="https://dolphin-emu.org"
license=('GPL-2.0-or-later')
depends=('fuse2')
conflicts=('dolphin-emu' 'dolphin-emu-git')
options=(!strip !debug)
_appimage="dolphin-${pkgver}-x64.AppImage"
source=("https://dl.dolphin-emu.org/releases/${pkgver}/${_appimage}")
noextract=("${_appimage}")
sha512sums=('07c2b88744f3a21a81a9312599c53241a316cac0b2fda9389227c9a0468f31b7f517a52833701ab5705cb0c78b3e55106a83455916ecdd54013f53fc92b2a3bf')

prepare() {
  cd "${srcdir}"
  chmod +x "${_appimage}"

  ./"${_appimage}" --appimage-extract usr/share/applications/dolphin-emu.desktop
  ./"${_appimage}" --appimage-extract usr/share/icons
}

build() {
  sed -i -E "s|Exec=dolphin-emu|Exec=env DESKTOPINTEGRATION=false APPIMAGELAUNCHER_DISABLE=true /opt/dolphin-emu/dolphin-emu.AppImage|" \
            "squashfs-root/usr/share/applications/dolphin-emu.desktop"
}

package() {
  install -Dm755 "${srcdir}/${_appimage}" "${pkgdir}/opt/dolphin-emu/dolphin-emu.AppImage"

  install -dm644 "${pkgdir}/usr/share/"
  cp -a --no-preserve=mode,ownership "${srcdir}/squashfs-root/usr/share/icons" \
                                     "${pkgdir}/usr/share/"

  install -Dm644 "${srcdir}/squashfs-root/usr/share/applications/dolphin-emu.desktop" \
                 "${pkgdir}/usr/share/applications/dolphin-emu.desktop"

  install -dm644 "${pkgdir}/usr/bin"
  ln -s /opt/dolphin-emu/dolphin-emu.AppImage "${pkgdir}/usr/bin/dolphin-emu"
}
