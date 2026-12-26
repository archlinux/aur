# Maintainer: Yegor Pomortsev <yegor@pomortsev.com>
# Contributor: Chip Collier <photex@gmail.com>
# Upstream: Fender Musical Instruments Corporation

pkgname='fender-studio-pro-8'
pkgver='8.2.2.115879'
pkgrel='2'
pkgdesc='Digital audio workstation (DAW), used to create, record, mix and master music'
arch=('x86_64')
url='https://www.fender.com/redirects/studiopro_product_page'
license=('LicenseRef-Fender-Studio-Pro-EULA AND LicenseRef-CCL-3rd-Party AND LicenseRef-FMIC-3rd-Party')
depends=('alsa-lib' 'wayland' 'sdbus-cpp' 'libatomic' 'libgcc' 'libstdc++' 'glibc'
         'fontconfig' 'openssl-3' 'util-linux-libs' 'libunistring' 'libglvnd'
         'libxkbcommon' 'hicolor-icon-theme')
optdepends=('jack' 'pipewire' 'vulkan-icd-loader' 'vulkan-driver' 'ffmpeg8.1' 'avahi')
provides=('clap-host' 'vst3-host')
conflicts=('studio-one-7')
options=(!strip !debug)
# Note: Please download "Installer for Linux (deb)" (studiopro8-x86_64.deb) manually from https://my.fender.com/products/detail/1781
source=("studiopro8-x86_64.deb::local://studiopro8-x86_64.deb")
sha256sums=('a39e91e1d2cd60b8106ea393e615c5b11c7994ca1bf2223bed8c4b9148582a4e')

package() {
  # Unpack package contents
  bsdtar -xf "${srcdir}/data.tar.gz" -C "${pkgdir}/"

  # Fix permissions (777 -> 755)
  chmod -R g-w,o-w "${pkgdir}/opt"
  chmod -R g-w,o-w "${pkgdir}/usr"

  # Create our shared extensions location (based on deb pkg postinst script)
  mkdir -p "${pkgdir}/var/opt/Fender/Extensions"
  chmod 777 "${pkgdir}/var/opt/Fender"
  chmod 777 "${pkgdir}/var/opt/Fender/Extensions"

  # Install MIME type icons
  for icon in "${pkgdir}"/usr/share/icons/hicolor/scalable/mimetypes/studioapp8/*; do
    iconname=$(basename "${icon}")
    ln -s -r -f "${pkgdir}/usr/share/icons/hicolor/scalable/mimetypes/studioapp8/${iconname}" \
      "${pkgdir}/usr/share/icons/hicolor/scalable/mimetypes/${iconname}"
  done

  # Copy licenses to standard location
  install -d -m755 "$pkgdir/usr/share/licenses/$pkgname/"
  install -D -m644 -t "${pkgdir}/usr/share/licenses/${pkgname}" "${pkgdir}/opt/Fender/Studio Pro 8/license/CCL 3rd Party Licenses.txt"
  install -D -m644 -t "${pkgdir}/usr/share/licenses/${pkgname}" "${pkgdir}"/opt/Fender/"Studio Pro 8"/license/EULA{,-de,-es,-fr,-it,-ja,-pt,-zh}.txt
  install -D -m644 -t "${pkgdir}/usr/share/licenses/${pkgname}" "${pkgdir}/opt/Fender/Studio Pro 8/license/FMIC 3rd Party Licenses.txt"
}
