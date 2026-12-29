pkgname=liber-bin
pkgver=1.0.26
pkgrel=1
pkgdesc="Fast, local-first native Rust email client"
arch=('x86_64')
url="https://liber.sh"
license=('LicenseRef-PolyForm-Noncommercial-1.0.0')
depends=('dbus')
optdepends=(
  'chromium: frameless GPU-accelerated app window'
  'google-chrome: frameless GPU-accelerated app window'
  'brave-bin: frameless GPU-accelerated app window'
)
provides=('liber')
conflicts=('liber')
source=("https://github.com/nickheyer/liber-releases/releases/download/v${pkgver}/liber-v${pkgver}-linux-x86_64.tar.gz")
sha256sums=('c568d3a569f73db7086f31fec802d5c836ee6b120f655eaed1a6a6364a464a7c')

package() {
  install -Dm755 "${srcdir}/liber" "${pkgdir}/usr/bin/liber"
  install -Dm644 "${srcdir}/liber.desktop" "${pkgdir}/usr/share/applications/liber.desktop"
  install -Dm644 "${srcdir}/liber.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/liber.svg"
}
