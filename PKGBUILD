# Contributor: Mr.Smith1974 < ... >
# Maintainer: Jonathan Hilger <joni dot hilger at yahoo dot de>
pkgname=vpinball
pkgver=10.9.0_rc4
pkgrel=1
pkgdesc="An open source pinball table editor and simulator - BGFX standalone (binary) version"
arch=('x86_64')
url="https://github.com/vpinball/vpinball"
license=('GPL-3.0-or-later' 'LicenseRef-MAME')
depends=('python' 'glibc' 'libasan' 'libatomic'  'libgfortran' 'libgcc' 'libgomp' 'liblsan' 'libobjc' 'libquadmath' 'libstdc++' 'libtsan' 'libubsan' 'python-lxml' 'python-pillow' 'libxkbcommon' 'libx11' 'nasm' 'wayland' 'systemd-libs' 'mesa' 'zlib-ng' 'alsa-lib')
makedepends=('unzip' 'cmake' 'git' 'curl')
provides=('vpinball')
conflicts=('vpinball-git')
source=("https://github.com/vpinball/vpinball/releases/download/v10.9.0-7482-60138bc76/VPinballX-10.9.0-7482-60138bc76-linux-x64-Release.tar.gz"
	"vpinball.desktop"
	"visualpinball_screen1.jpg")
sha256sums=('110c78fa2637e11ebf6a506e462d61943e387a418823190b4e0b420e4ab9c851'
            '6f7703d2d8b6f5f89fceb5696300b889a386faacb038ba4a1892a54205e40778'
            'ca5d4a89d1a137eba199ebd91463d3df7fe90fd47ff41c73d6f456d879ab5011')

package() {
  mkdir -p "${pkgdir}/usr/bin"
  mkdir -p "${pkgdir}/opt/vpinball/tables"
  mkdir -p "${pkgdir}/usr/share/applications"
  mkdir -p "${pkgdir}/usr/share/doc/vpinball"
  mkdir -p "${pkgdir}/usr/share/pixmaps"
  cd "${pkgdir}/opt/${pkgname}"
  tar -xf ${srcdir}/VPinballX*.tar.gz
  #
  chmod 775 "${pkgdir}/opt/vpinball/tables"
  magick "${pkgdir}/opt/vpinball/assets/vpinball.webp" "${pkgdir}/opt/vpinball/assets/vpinball.png"
  #
  install -Dm 644 "${pkgdir}/opt/${pkgname}/docs/license.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  mv docs/* "${pkgdir}/usr/share/doc/vpinball/" 
  install -Dm 644 "${pkgdir}/opt/vpinball/assets/vpinball.png"  "${pkgdir}/usr/share/icons/hicolor/128x128/apps/vpinball.png"
  install -Dm 644 "${srcdir}/vpinball.desktop"			"${pkgdir}/usr/share/applications/vpinball.desktop"
  install -Dm 644 "${srcdir}/visualpinball_screen1.jpg"		"${pkgdir}/usr/share/pixmaps/visualpinball_screen1.jpg"
  ln -s "/opt/vpinball/VPinballX_BGFX" 				"${pkgdir}/usr/bin/VPinballX_BGFX"
}  # package

post_install() {
  gtk-update-icon-cache -q -t -f /usr/share/icons/hicolor
}

post_remove() {
  gtk-update-icon-cache -q -t -f /usr/share/icons/hicolor
}
