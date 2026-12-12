# Maintainer: Robert Zhou <meep (dot) aur (at) meepzh (dot) com>
# Co-Maintainer: William Tang <galaxyking0419@gmail.com>

pkgname=adp-desktop-sdk
pkgver=6.4.14
pkgrel=1
pkgdesc='ADP Desktop SDK'
arch=('x86_64')
url="https://www.autodesk.com/"
license=('custom')
depends=(
         'at-spi2-core'
         'attr'
         'cairo'
         'curl'
         'gcc-libs'
         'gdk-pixbuf2'
         'glib2'
         'glibc'
         'gtk3'
         'libcap'
         'libsoup'
         'libx11'
         'libxrandr'
         'pango'
         'util-linux-libs'
         'webkit2gtk'
         )

DLAGENTS+=('manual::/usr/bin/echo \ \ Note: Please download the package manually from the official website')
source=("manual://adp-desktop-sdk.zip")
b2sums=('482e04a9b7114583e69ba6113d84943bb3adfebe3ad8d9a704cc82e9995c36145ba08dd1b2faa7b973a49c9654c1924bb70c30f60e1c0ff7b071ff1e9edd68de')

options=(!strip)

package() {
  install -d "${pkgdir}/opt/Autodesk/AdpDesktopSDK/bin"
  cp -ra "${srcdir}/." "${pkgdir}/opt/Autodesk/AdpDesktopSDK/bin/"
  rm "${pkgdir}/opt/Autodesk/AdpDesktopSDK/bin/adp-desktop-sdk.zip"
}
