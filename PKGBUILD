# Maintainer: xxnuo <alexcheery5@gmail.com>
# Contributor: w
# Gemini uses the system Electron runtime. The upstream application stays proprietary.
pkgname=gemini-desktop-linux-bin
_pkgname=gemini-desktop-linux
pkgver=1.28.7
pkgrel=1
pkgdesc='Unofficial Linux port of the official Google Gemini desktop app (prebuilt binary)'
arch=('x86_64')
url='https://github.com/xxnuo/gemini-desktop-linux'
license=('LicenseRef-proprietary' 'MIT')
depends=('electron44' 'at-spi2-core' 'glib2' 'glibc' 'libgcc' 'bash' 'xdg-utils' 'hicolor-icon-theme')
optdepends=(
  'bubblewrap: sandboxed local command execution'
  'xdg-desktop-portal: global shortcuts, screen sharing, and Wayland computer control'
  'pipewire: screen sharing and Wayland computer control'
  'gstreamer: PipeWire screen capture for Wayland computer control'
  'gst-plugins-good: JPEG encoding for Wayland computer control capture'
  'libappindicator: tray icon support'
)
provides=('gemini-desktop-linux' 'gemini-desktop')
conflicts=('gemini-desktop-linux' 'gemini-desktop' 'gemini-desktop-bin')
options=('!strip' '!debug')
source=(
  "${_pkgname}-${pkgver}-${pkgrel}-${CARCH}.pkg.tar.zst::${url}/releases/download/v${pkgver}-${pkgrel}/${_pkgname}-${pkgver}-${pkgrel}-${CARCH}.pkg.tar.zst"
)
noextract=("${_pkgname}-${pkgver}-${pkgrel}-${CARCH}.pkg.tar.zst")
sha256sums=('44a01050c2744bfff5391e171a4b9dde4fb6e06cfe3ec771b2e61b927206431c')

package() {
  bsdtar --no-same-owner -xf "${srcdir}/${_pkgname}-${pkgver}-${pkgrel}-${CARCH}.pkg.tar.zst" -C "${pkgdir}" usr
  mv "${pkgdir}/usr/share/licenses/${_pkgname}" "${pkgdir}/usr/share/licenses/${pkgname}"
  mv "${pkgdir}/usr/share/doc/${_pkgname}" "${pkgdir}/usr/share/doc/${pkgname}"
}
