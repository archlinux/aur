# Maintainer: Rotko Networks <ops@rotko.net>
pkgname=wlq-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Remote into your Omarchy / Hyprland Wayland desktop over WebTransport/QUIC (prebuilt server + native X11/Wayland client)"
arch=('x86_64')
url="https://github.com/rotkonetworks/wlq"
license=('MIT' 'Apache-2.0')
depends=('opus' 'gcc-libs')
optdepends=(
  'openssh: SSH wlq.info bootstrap for wlq-connect'
  'pipewire: desktop audio streaming via pw-record'
  'hyprland: Wayland compositor (Omarchy default)'
  'sway: alternative wlroots Wayland compositor'
)
provides=('wlq')
conflicts=('wlq' 'wlq-git')
install='wlq-bin.install'
source=("wlq-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz::https://github.com/rotkonetworks/wlq/releases/download/v${pkgver}/wlq-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('9f0900d8820525c0ebaedb6df82815c4cfde2f90452cb2b8158b63e6896af7aa')

package() {
  install -Dm755 "${srcdir}/wlq" "${pkgdir}/usr/bin/wlq"
  install -Dm755 "${srcdir}/wlq-view" "${pkgdir}/usr/bin/wlq-view"
  install -Dm755 "${srcdir}/wlq-connect" "${pkgdir}/usr/bin/wlq-connect"
  install -Dm644 "${srcdir}/wlq.service" "${pkgdir}/usr/lib/systemd/user/wlq.service"
  install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${srcdir}/LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${srcdir}/LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
