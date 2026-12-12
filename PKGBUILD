# Maintainer: Robert Zhou <meep (dot) aur (at) meepzh (dot) com>
# Co-Maintainer: William Tang <galaxyking0419@gmail.com>

pkgname=adp-desktop-sdk
pkgver=7.0.4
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
b2sums=('d48cc54e9b631ca0365da15b24d6c2c1c7b86d6efde74120809ca99e5ddacbaa9dc1f5b74c4abce105b3d205bbf7bf2392b61d9ba979c1b8c446462b3c7dcb02')

options=(!strip)

package() {
  install -d "${pkgdir}/opt/Autodesk/AdpDesktopSDK/bin"
  cp -ra "${srcdir}/." "${pkgdir}/opt/Autodesk/AdpDesktopSDK/bin/"
  rm "${pkgdir}/opt/Autodesk/AdpDesktopSDK/bin/adp-desktop-sdk.zip"
}
