# Maintainer: Woro <woro@tanieddosy.pl>
pkgname=lomi-bin
pkgver=0.8.5
pkgrel=1
pkgdesc='A workspace for terminal-driven development'
arch=('x86_64')
url='https://github.com/lomi-dev/lomi'
license=('Apache-2.0')
depends=('gtk3' 'webkit2gtk-4.1' 'hicolor-icon-theme' 'alsa-lib')
optdepends=(
  'git: source control and repository history'
  'org.freedesktop.secrets: remember account sessions and securely store AI API keys'
  'gtk-layer-shell: show the dictation voice bar as an overlay on Wayland'
)
provides=('lomi')
conflicts=('lomi')
options=('!strip' '!debug')
source_x86_64=("Lomi_${pkgver}_amd64.deb::${url}/releases/download/v${pkgver}/Lomi_${pkgver}_amd64.deb")
# The publication workflow replaces SKIP with the released DEB's SHA-256.
sha256sums_x86_64=('71b58428e16d21e35513d0fa701556ab8c33b028d551240c510fa8b1febb5e29')

package() {
  tar -xf data.tar.gz -C "${pkgdir}/"
}
