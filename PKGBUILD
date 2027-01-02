# Maintainer: Rotko Networks <ops@rotko.net>
pkgname=wlq-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Remote into your Omarchy / Hyprland Wayland desktop over WebTransport/QUIC (prebuilt wlqd daemon + wlq client)"
arch=('x86_64')
url="https://github.com/rotkonetworks/wlq"
license=('MIT' 'Apache-2.0')
depends=('opus' 'gcc-libs')
optdepends=(
  'openssh: SSH bootstrap, tunneling, and authorized_keys auth'
  'pipewire: desktop audio streaming via pw-record'
  'hyprland: Wayland compositor (Omarchy default)'
  'sway: alternative wlroots Wayland compositor'
)
provides=('wlq')
conflicts=('wlq' 'wlq-git')
install='wlq-bin.install'
source=("wlq-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz::https://github.com/rotkonetworks/wlq/releases/download/v${pkgver}/wlq-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('51f02370e640c52b4056b7a7ae94f153d4c214eaa0b7e45c20b98e69a9bd9b59')

package() {
  install -Dm755 "${srcdir}/wlqd" "${pkgdir}/usr/bin/wlqd"
  install -Dm755 "${srcdir}/wlq" "${pkgdir}/usr/bin/wlq"
  ln -s wlq "${pkgdir}/usr/bin/wlq-view"
  install -Dm644 "${srcdir}/wlq.service" "${pkgdir}/usr/lib/systemd/user/wlq.service"
  install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${srcdir}/LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${srcdir}/LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
