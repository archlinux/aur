pkgname=liber-bin
pkgver=1.0.27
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
sha256sums=('a3403cb9119900a0c0e3705a421ec038158a38b67114492371bebf2b2d7e3bb9')

package() {
  install -Dm755 "${srcdir}/liber" "${pkgdir}/usr/bin/liber"
  install -Dm644 "${srcdir}/liber.desktop" "${pkgdir}/usr/share/applications/liber.desktop"
  install -Dm644 "${srcdir}/liber.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/liber.svg"
}
