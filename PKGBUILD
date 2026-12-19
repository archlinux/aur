# Maintainer: Muflone http://www.muflone.com/contacts/english/
# Contributor: mak <mak@localhost>

pkgname=spartanport-bin
_pkgname=${pkgname%-*}
pkgver=3.3.0
pkgrel=1
pkgdesc="God of War III Remastered native PC port (requires your own game dump)"
arch=('x86_64')
url="https://github.com/FelipePrado0/SpartanPort"
license=('GPL-2.0-or-later')
depends=('glibc' 'gcc-libs' 'systemd-libs' 'vulkan-icd-loader' 'fuse2')
provides=('gow3-pc')
conflicts=('gow3-pc')
options=('!strip')
source=("spartanport-x86_64-${pkgver}.AppImage"::"https://github.com/FelipePrado0/SpartanPort/releases/download/windows-v${pkgver}/spartanport-x86_64.AppImage"
        "${_pkgname}"
        "${_pkgname}.desktop")
sha256sums=('1d353d9d54fb54135eaca2b4f4de0eaa56dc48cc90a19c62f7843e29fd4948d8'
            'c02dbfa8368f68bffff2f8cfe29c5cb79b76203089aa64f620a1a8173057b1de'
            '9b98973606a4c2a170700adfe6e3abeba6375db72c4dd5b148f2a105139d6f31')

prepare() {
  chmod u+x "spartanport-x86_64-${pkgver}.AppImage"
  "./spartanport-x86_64-${pkgver}.AppImage" --appimage-extract
  # Fix permission to all files and dirs
  chmod -R u+rwX,go+rX,go-w "squashfs-root"
}

package() {
  install -d -m 755 "${pkgdir}/opt"
  mv "squashfs-root" "${pkgdir}/opt/${_pkgname}"
  install -D -m 755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -d -m 755 "${pkgdir}/usr/share/icons/hicolor/256x256/apps"
  ln -s "/opt/${_pkgname}/spartanport.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"
  install -D -m 755 "${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
}
