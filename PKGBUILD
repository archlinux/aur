# Maintainer: qiaozhi <qzsong [at] proton.me>
# Contributor: onurmercury <onurmercury at proton dot me>

# Releases and details about the project can be found at:
# https://github.com/Stremio/stremio-service
#
# Check new releases:
# curl -sf https://api.github.com/repos/Stremio/stremio-service/releases | grep -om1 '"tag_name": *"[^"]*"' | awk -F'"' '{print $4}'

_debname=stremio-service

pkgname="$_debname-bin"
pkgver=0.1.22
pkgrel=1
pkgdesc="The companion app of Stremio Web"
arch=('x86_64')
url="https://github.com/Stremio/stremio-service"
license=('GPL-2.0')
depends=('cairo'
         'gcc-libs'
         'gdk-pixbuf2'
         'glib2'
         'glibc'
         'gtk3'
         'libayatana-appindicator')
conflicts=("$_debname")
provides=("$_debname")
source=("${_debname}_v${pkgver}-${arch}.deb::https://github.com/Stremio/stremio-service/releases/download/v${pkgver}/${_debname}_amd64.deb")
sha512sums=('2c18b8030d88e530491db86ca2ca79c07da30858dcc22a5a681c8b62390e730e39e825462989f56a283b2403a851f029d06d17ff9784ec096799a7138c603d17')

package() {
  bsdtar -xf data.tar.xz -C "$pkgdir/"

  # Remove Debian specific documents
  rm -rf "$pkgdir/usr/share/doc/"
}
