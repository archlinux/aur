# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Maintainer: Atakku <atakkudev@gmail.com>

pkgname=blockbench-bin
_pkgname="${pkgname%-bin}"
_pkgname_orig=Blockbench
pkgver=5.2.4
pkgrel=2
pkgdesc='A low-poly 3D model editor'
arch=(x86_64 armv7h)
url='https://blockbench.net'
license=('GPL-3.0-or-later')
depends=(
  alsa-lib     # libasound.so.2
  at-spi2-core # libatk-1.0.so.0, libatk-bridge-2.0.so.0, libatspi.so.0
  cairo        # libcairo.so.2
  dbus         # libdbus-1.so.3
  expat        # libexpat.so.1
  glib2        # libgio-2.0.so.0, libglib-2.0.so.0, libgobject-2.0.so.0
  glibc        # libc.so.6, libdl.so.2, libm.so.6, libpthread.so.0
  gtk3         # libgtk-3.so.0
  hicolor-icon-theme
  libcups       # libcups.so.2
  libgcc        # libgcc_s.so.1
  libx11        # libX11.so.6
  libxcb        # libxcb.so.1
  libxcomposite # libXcomposite.so.1
  libxdamage    # libXdamage.so.1
  libxext       # libXext.so.6
  libxfixes     # libXfixes.so.3
  libxkbcommon  # libxkbcommon.so.0
  libxrandr     # libXrandr.so.2
  mesa          # libgbm.so.1
  nspr          # libnspr4.so
  nss           # libnss3.so, libnssutil3.so, libsmime3.so
  pango         # libpango-1.0.so.0
  systemd-libs  # libudev.so.1
)
makedepends=(gzip)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=(!debug)
source=("https://github.com/JannisX11/blockbench/releases/download/v${pkgver}/Blockbench_${pkgver}.deb")
sha256sums=('fa41d45ef9f8936c99ad7b3777d2e37a0ea30c342914f6c8966d42b6183887a1')

package() {
  bsdtar -xf data.tar.xz -C "${pkgdir}/"

  mv "${pkgdir}/opt/${_pkgname_orig}" "${pkgdir}/opt/${_pkgname}"
  gzip -d "${pkgdir}/usr/share/doc/${_pkgname}/changelog.gz"

  sed -i "s:/opt/${_pkgname_orig}:/opt/${_pkgname}:" "${pkgdir}/usr/share/applications/net.blockbench.blockbench.desktop"

  mkdir -p "${pkgdir}/usr/bin"
  ln -s "/opt/${_pkgname}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
}
