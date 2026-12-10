# Maintainer: Junho <jjunho@gmail.com>
pkgname=delfino-g3-bin
pkgver=3.6.9.4
pkgrel=1
pkgdesc="Wizvera WizIN-Delfino G3 Korean banking/public-sector certificate security client"
arch=('x86_64')
url="https://www.wizvera.com/"
license=('LicenseRef-proprietary')
depends=(
  'atk'
  'cairo'
  'fontconfig'
  'freetype2'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'libice'
  'libsm'
  'libtool'
  'libx11'
  'libxext'
  'libxrender'
  'nss'
  'pango'
  'zlib'
  'desktop-file-utils'
)
provides=('delfino-g3')
conflicts=('delfino-g3')
options=('!strip')
install="${pkgname}.install"
source=(
  "${pkgname}-${pkgver}.deb::https://download.kbcard.com/security/wizvera/delfino-g3/delfino-g3_amd64.deb"
  "delfino.conf"
)
noextract=("${pkgname}-${pkgver}.deb")
sha256sums=(
  '74065374c7aae94b74d79bc4a6fe67508c8355f54d79f97a8db6383fd35a1d95'
  '1565c69bf0aefb8976c0601fb9be9b80f97773cfdf0c352069ad57e55da7c2b1'
)

prepare() {
  mkdir -p "${srcdir}/extracted"
  bsdtar -xf "${srcdir}/${pkgname}-${pkgver}.deb" -C "${srcdir}/extracted"
}

package() {
  bsdtar --no-same-owner -xf "${srcdir}/extracted/data.tar.gz" -C "${pkgdir}"

  # Remove empty /usr/lib64 directory from the Debian package (Arch uses /usr/lib)
  rmdir "${pkgdir}/usr/lib64" 2>/dev/null || true

  # Keep bundled legacy libraries (libpng12, gtk2/gdk2) isolated in /opt/wizvera/delfino
  install -Dm644 "${srcdir}/delfino.conf" "${pkgdir}/etc/ld.so.conf.d/delfino.conf"
}
