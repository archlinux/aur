# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tinyasr-gui-bin
_pkgname=tinyasr-gui
pkgver=0.3.0
pkgrel=1
pkgdesc="Offline desktop voice-to-text and dictation GUI powered by tinyasr"
arch=('x86_64' 'aarch64')
url="https://github.com/Hr-ArshA/tinyasr-gui"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'openssl-3' 'glib2' 'cairo' 'gdk-pixbuf2' 'gtk3' 'libsoup3' 'webkit2gtk-4.1' 'alsa-lib' 'libayatana-appindicator')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Hr-ArshA/tinyasr-gui/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.deb::${_dl}/tinyasr-gui_${pkgver}_amd64.deb")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.deb::${_dl}/tinyasr-gui_${pkgver}_arm64.deb")
noextract=("${_pkgname}-${pkgver}-${CARCH}.deb")
sha256sums=('170006396e93f5fb1a3e119021141c86aed775b4e8bedb4579974702f19a6429')
sha256sums_x86_64=('df2d94abb2d0204e7d8b7ce1b50720d72f3962805ee6f1b02e1f1c144e581faa')
sha256sums_aarch64=('8591a0b57129d6e0eede07250303b281a1a4c8279ee60d3eaad507e9dc424407')

package() {
  bsdtar -xOf "${_pkgname}-${pkgver}-${CARCH}.deb" 'data.tar*' | bsdtar -xpf - -C "${pkgdir}"
  chmod 755 "${pkgdir}" "${pkgdir}/usr" "${pkgdir}/usr/bin" "${pkgdir}/usr/share" "${pkgdir}/usr/share/applications"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
