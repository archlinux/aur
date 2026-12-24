# Maintainer: xxnuo <alexcheery5@gmail.com>
# Contributor: w
# Gemini uses the system Electron runtime. The upstream application stays proprietary.
pkgname=gemini-desktop-linux-bin
_pkgname=gemini-desktop-linux
pkgver=1.28.7
pkgrel=3
pkgdesc='Unofficial Linux port of the official Google Gemini desktop app (prebuilt binary)'
arch=('x86_64')
url='https://github.com/xxnuo/gemini-desktop-linux'
license=('LicenseRef-proprietary' 'MIT')
depends=('electron44' 'at-spi2-core' 'glib2' 'glibc' 'libgcc' 'bash' 'xdg-utils' 'hicolor-icon-theme')
optdepends=(
  'bubblewrap: sandboxed local command execution'
  'xdg-desktop-portal: global shortcuts, screen sharing, and Wayland computer control'
  'pipewire: screen sharing and Wayland computer control'
  'gstreamer: Wayland screen sharing and computer control'
  'python: Wayland screen sharing and Tasks Python tool'
  'python-gobject: Wayland screen sharing'
  'gst-plugin-pipewire: Wayland screen sharing'
  'gst-plugins-base: Wayland screen sharing'
  'gst-plugins-good: PNG/JPEG encoding for Wayland screen sharing and computer control'
  'libappindicator: tray icon support'
)
provides=('gemini-desktop-linux' 'gemini-desktop')
conflicts=('gemini-desktop-linux' 'gemini-desktop' 'gemini-desktop-bin')
options=('!strip' '!debug')
source=(
  "${_pkgname}-${pkgver}-${pkgrel}-${CARCH}.pkg.tar.zst::${url}/releases/download/v${pkgver}-${pkgrel}/${_pkgname}-${pkgver}-${pkgrel}-${CARCH}.pkg.tar.zst"
)
noextract=("${_pkgname}-${pkgver}-${pkgrel}-${CARCH}.pkg.tar.zst")
sha256sums=('68bfdf3ab8c0ea313812d46be8b8c09bfa510921106b0449025d18c1b6e79153')

package() {
  bsdtar --no-same-owner -xf "${srcdir}/${_pkgname}-${pkgver}-${pkgrel}-${CARCH}.pkg.tar.zst" -C "${pkgdir}" usr
  mv "${pkgdir}/usr/share/licenses/${_pkgname}" "${pkgdir}/usr/share/licenses/${pkgname}"
  mv "${pkgdir}/usr/share/doc/${_pkgname}" "${pkgdir}/usr/share/doc/${pkgname}"
}
