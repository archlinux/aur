# Maintainer: mwawrzyniak <mwawrzyniak@cmstactical.net>
# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Contributor: mariusn <marius@softpedia.com>
# Contributor: HanFox <hanfox.co.uk>
# Contributor: Xyon <admin@jbladen.co.uk>
# Contributor: Doug Newgard <scimmia22@outlook.com>

pkgname=trillian
pkgver=6.3.0.2
_pkgver="${pkgver%????}"
pkgrel=2
pkgdesc='A commercial, multi-protocol and cross-platform IM client'
arch=(x86_64)
url='https://trillian.im'
license=('LicenseRef-proprietary')
depends=(
  hicolor-icon-theme
  openssl-1.1
  wayland
  atkmm           # libatkmm-1.6.so.1
  cairo           # libcairo.so.2
  cairomm         # libcairomm-1.0.so.1
  expat           # libexpat.so.1
  gdk-pixbuf2     # libgdk_pixbuf-2.0.so.0
  glib2           # libgio-2.0.so.0, libglib-2.0.so.0, libgobject-2.0.so.0
  glibc           # libc.so.6, libdl.so.2, libm.so.6, libpthread.so.0, libresolv.so.2
  glibmm          # libgiomm-2.4.so.1, libglibmm-2.4.so.1
  gtk3            # libgtk-3.so.0, libgdk-3.so.0
  gtkmm3          # libgdkmm-3.0.so.1, libgtkmm-3.0.so.1
  libgcc          # libgcc_s.so.1
  libnotify       # libnotify.so.4
  libsecret       # libsecret-1.so.0
  libsigc++       # libsigc-2.0.so.0
  libstdc++       # libstdc++.so.6
  libx11          # libX11.so.6
  libxss          # libXss.so.1
  pango           # libpangocairo-1.0.so.0
  pangomm         # libpangomm-1.4.so.1
  util-linux-libs # libuuid.so.1
  zlib            # libz.so.1
)
optdepends=('libappindicator-gtk3: tray icon support')
options=(!debug)
source=("https://www.trillian.im/get/linux/${_pkgver}/${pkgname}_${pkgver}_amd64.deb")
sha256sums=('e50bef02577d202fba0c0595b324fa068c8ac7ed16500f940bcab54419f08ea8')

package() {
  tar -xf data.tar.xz -C "${pkgdir}"

  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "/usr/share/doc/${pkgname}/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
