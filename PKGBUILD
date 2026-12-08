# Maintainer: Robin H. <robin@blckct.io>
pkgname=alfaview
pkgver=9.31.3
pkgrel=1
pkgdesc='High quality audio video conferencing for professional online meetings and live classes'
arch=('x86_64')
url='https://alfaview.com/'
license=('unknown')
# not sure about the deps, copy-pasted from debian package (feedback required)
depends=('ttf-roboto' 'libsecret' 'xdg-utils' 'freetype2' 'fontconfig' 'gst-plugins-good' 'gst-plugins-bad' 'libxfixes' 'alsa-lib' 'libxkbcommon' 'dbus' 'libpulse')
options=('!strip')
provides=("alfaview=${pkgver}")
install="$pkgname.install"
source=("https://assets.alfaview.com/stable/linux/deb/${pkgname}_${pkgver}.deb")
noextract=("${pkgname}_${pkgver}.deb")
sha256sums=('f3c857132b39d16b7ba97ed7d05d6d28762ac600fd6be7326311f91ef1f7aca2')

prepare() {
  mkdir -p deb-data
  bsdtar -O -xf "${pkgname}_${pkgver}.deb" data.tar.xz | bsdtar -C ./deb-data -xJf -
}

package() {
  mv deb-data/* "${pkgdir}/"
  mkdir -p "${pkgdir}/usr/bin"
  ln -sf /opt/alfaview/alfaview "${pkgdir}/usr/bin/alfaview"
}
