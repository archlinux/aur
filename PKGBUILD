# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tinyasr-gui-bin
_pkgname=tinyasr-gui
pkgver=0.1.0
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
sha256sums_x86_64=('8b67ea9bc34a110cc87c1e5bfb278aeacfecc61333970f46fe7163e811011a8a')
sha256sums_aarch64=('9ce33df6a559a937abc585ac92bff09b2877fe2a7e860222fa521e1dbe44bc8a')

package() {
  bsdtar -xOf "${_pkgname}-${pkgver}-${CARCH}.deb" 'data.tar*' | bsdtar -xpf - -C "${pkgdir}"
  chmod 755 "${pkgdir}" "${pkgdir}/usr" "${pkgdir}/usr/bin" "${pkgdir}/usr/share" "${pkgdir}/usr/share/applications"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
