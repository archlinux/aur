# Maintainer: txtsd <aur.archlinux@ihavea.quest>

pkgname=lunasea-bin
_pkgname="${pkgname%%-bin}"
pkgver=11.0.0
pkgrel=2
pkgdesc='A fully-featured open-source self-hosted controller focused on giving you a seamless experience between all of your self-hosted media software remotely on your devices'
arch=('x86_64')
url='https://www.lunasea.app'
license=('GPL-3.0-or-later')
depends=(
  at-spi2-core # libatk-1.0.so.0
  cairo        # libcairo-gobject.so.2, libcairo.so.2
  fontconfig   # libfontconfig.so.1
  gdk-pixbuf2  # libgdk_pixbuf-2.0.so.0
  glib2        # libgio-2.0.so.0, libglib-2.0.so.0, libgobject-2.0.so.0
  glibc        # ld-linux-x86-64.so.2, libc.so.6, libdl.so.2, libm.so.6, libpthread.so.0
  gtk3         # libgdk-3.so.0, libgtk-3.so.0
  harfbuzz     # libharfbuzz.so.0
  libepoxy     # libepoxy.so.0
  libgcc       # libgcc_s.so.1
  libstdc++    # libstdc++.so.6
  pango        # libpango-1.0.so.0, libpangocairo-1.0.so.0
  zlib         # libz.so.1
)
optdepends=(
  'sabnzbd: Usenet downloader'
  'nzbget: Usenet downloader'
  'sonarr: Smart PVR for newsgroup and torrent users'
  'radarr: Movie organizer/manager for usenet and torrent users'
  'lidarr: Music collection manager for newsgroup and torrent users'
  'overseerr: Request management and media discovery tool for the Plex ecosystem'
  'tautulli: A monitoring and tracking tool for Plex Media Server'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=(!debug)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/JagandeepBrar/${_pkgname}/releases/download/v${pkgver}/${_pkgname}-linux-amd64.tar.gz")
noextract=("${pkgname}-${pkgver}.tar.gz")
sha256sums=('d17d2bb1261ac3bdeb950fb1e9add9583e4f90e612933bb39d60bb90bebe1137')

package() {
  cd "${srcdir}"

  install -dm755 "${pkgdir}/opt/${_pkgname}"
  install -dm755 "${pkgdir}/usr/bin"
  bsdtar -xf "${pkgname}-${pkgver}.tar.gz" -C "${pkgdir}/opt/${_pkgname}"
  ln -s "/opt/${_pkgname}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
}
