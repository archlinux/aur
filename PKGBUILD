# Maintainer: Muflone http://www.muflone.com/contacts/english/
# Contributor: mak <mak@localhost>

pkgname=spartanport-bin
_pkgname=${pkgname%-*}
pkgver=3.1.0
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
sha256sums=('f0283807e56f4acc8cc7e5a4a0f5617086887e163111a5cc6f5f3f7ce312b941'
            'a344050159e31016e29824a511272f0a203ee7d12f4fbd817e9a1113c3e4cc54'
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
