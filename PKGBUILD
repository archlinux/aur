# Maintainer: txtsd <aur.archlinux@ihavea.quest>

pkgname=illarion-bin
_pkgname="${pkgname%-bin}"
pkgver=1.0.0.48
pkgrel=2
pkgdesc='The Illarion Launcher that is used to download the actual game and start it'
arch=(x86_64)
url='https://illarion.org'
license=('GPL-3.0-or-later')
depends=(
  bash
  java-runtime
  alsa-lib     # libasound.so.2
  at-spi2-core # libatk-1.0.so.0
  cairo        # libcairo-gobject.so.2, libcairo.so.2
  ffmpeg4.4    # libavcodec.so.58, libavformat.so.58
  fontconfig   # libfontconfig.so.1
  freetype2    # libfreetype.so.6
  gdk-pixbuf2  # libgdk_pixbuf-2.0.so.0
  glib2        # libgio-2.0.so.0, libglib-2.0.so.0, libgmodule-2.0.so.0, libgobject-2.0.so.0, libgthread-2.0.so.0
  glibc        # ld-linux-x86-64.so.2, libc.so.6, libdl.so.2, libm.so.6, libpthread.so.0, librt.so.1, libthread_db.so.1
  gtk3         # libgdk-3.so.0, libgtk-3.so.0
  libgcc       # libgcc_s.so.1
  libglvnd     # libGL.so.1
  libx11       # libX11.so.6
  libxext      # libXext.so.6
  libxi        # libXi.so.6
  libxrender   # libXrender.so.1
  libxtst      # libXtst.so.6
  libxxf86vm   # libXxf86vm.so.1
  pango        # libpango-1.0.so.0, libpangocairo-1.0.so.0, libpangoft2-1.0.so.0
)
provides=("${_pkgname}")
options=(!strip)
source=(
  "https://${_pkgname}.org/media/java/install/${_pkgname}-${pkgver}-amd64.deb"
  "${_pkgname}.desktop"
)
sha256sums=('b5e1633397d40cab2c5e19dbe17fb653a55bd8aa8f3c6c119bc2d88193f4d5d5'
            '9f3a8e6c3224a98d203307a30fc622f35d22bf5ada4a64634307d634ec4f5f8a')

package() {
  tar -xf "${srcdir}/data.tar.bz2" -C "${pkgdir}"
  rm -rf "${pkgdir}/opt/${_pkgname}/bin"
  rm -rf "${pkgdir}/opt/${_pkgname}/jre/lib/applet"

  cd "${pkgdir}"

  install -dm755 "usr/bin"
  ln -s "/opt/${_pkgname}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

  install -Dm644 "${srcdir}/${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 "${pkgdir}/opt/${_pkgname}/.install4j/${_pkgname}.png" "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"
}
