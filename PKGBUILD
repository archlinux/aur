# Maintainer: Rotko Networks <ops@rotko.net>
pkgname=wlq-bin
pkgver=0.3.0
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
sha256sums=('008771ccca616af962164a15c49af4e7c7b6466d4b076a44907b47d6d10937bb')

package() {
  install -Dm755 "${srcdir}/wlqd" "${pkgdir}/usr/bin/wlqd"
  install -Dm755 "${srcdir}/wlq" "${pkgdir}/usr/bin/wlq"
  ln -s wlq "${pkgdir}/usr/bin/wlq-view"
  install -Dm644 "${srcdir}/wlq.service" "${pkgdir}/usr/lib/systemd/user/wlq.service"
  install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${srcdir}/LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${srcdir}/LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
