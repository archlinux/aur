# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Maintainer: esrh - https://esrh.me

pkgname=dissent-bin
_pkgname="${pkgname%-bin}"
_fqpn=so.libdb.${_pkgname}
pkgver=0.0.50
pkgrel=3
pkgdesc='Discord client written in go and gtk4 (binary version)'
arch=(x86_64 aarch64)
url='https://github.com/diamondburned/dissent'
license=('GPL-3.0-only')
depends=(
  cairo          # libcairo.so.2, libcairo-gobject.so.2
  gdk-pixbuf2    # libgdk_pixbuf-2.0.so.0
  glib2          # libgio-2.0.so.0, libglib-2.0.so.0, libgobject-2.0.so.0, libgmodule-2.0.so.0
  glibc          # libc.so.6, libpthread.so.0, libresolv.so.2
  graphene       # libgraphene-1.0.so.0
  gtk4           # libgtk-4.so.1
  gtksourceview5 # libgtksourceview-5.so.0
  harfbuzz       # libharfbuzz.so.0
  hicolor-icon-theme
  libadwaita        # libadwaita-1.so.0
  libgcc            # libgcc_s.so.1
  libgirepository   # libgirepository-1.0.so.1
  libsoup3          # libsoup-3.0.so.0
  libspelling       # libspelling-1.so.2
  pango             # libpango-1.0.so.0, libpangocairo-1.0.so.0
  pcre2             # libpcre2-8.so.0
  vulkan-icd-loader # libvulkan.so.1
  webkitgtk-6.0     # libjavascriptcoregtk-6.0.so.1, libwebkitgtk-6.0.so.4
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source_x86_64=("dissent-linux-amd64-${pkgver}.tar.zst::https://github.com/diamondburned/dissent/releases/download/v${pkgver}/dissent-linux-amd64.tar.zst")
source_aarch64=("dissent-linux-arm64-${pkgver}.tar.zst::https://github.com/diamondburned/dissent/releases/download/v${pkgver}/dissent-linux-arm64.tar.zst")
sha256sums_x86_64=('a9dc0ca5a83c43c21ef4420e55bddc9129c0ad210503805499b61e1f51a5baec')
sha256sums_aarch64=('2cafbdf3008f0d98244f73251485f4844e614048cd087c72286ac90658eda239')

package() {
  install -Dm755 "bin/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

  cp -dr "share" "${pkgdir}/usr/"
}
