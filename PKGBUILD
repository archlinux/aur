# Maintainer: Snoopey <thomas dot h dot f dot wright at gmail dot com>
# Stable DEBs from the signed Anarlog update feed.
pkgname=anarlog-bin
pkgver=2.0.22
pkgrel=1
pkgdesc="AI notepad for meetings — local-first, E2EE desktop note-taking app"
arch=('x86_64' 'aarch64')
url="https://anarlog.so"
license=('MIT')
depends=(
  'gtk3'
  'libayatana-appindicator'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'libx11'
  'libxcb'
  'fontconfig'
  'freetype2'
  'libpipewire'
  'libpulse'
  'alsa-lib'
  'openssl-3'
  'gcc-libs'
  'ca-certificates'
  'desktop-file-utils'
  'xdg-utils'
  'hicolor-icon-theme'
)
optdepends=(
  'pipewire: audio capture at runtime'
)
provides=('anarlog')
conflicts=('anarlog')
options=('!strip')
_release="desktop_v${pkgver}"
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/fastrepl/anarlog/${_release}/LICENSE")
_asset_x86_64=01MAQ49AVPEQV22BGQ05ZXJT89
source_x86_64=("anarlog-${pkgver}-x86_64.deb::https://cdn.crabnebula.app/asset/${_asset_x86_64}")
_asset_aarch64=01MAQ49S4QFW6CEV3BEM8RTVWW
source_aarch64=("anarlog-${pkgver}-aarch64.deb::https://cdn.crabnebula.app/asset/${_asset_aarch64}")
sha256sums=('ba9cc3a7e074c5cfe3985d6956f24c9f7575592a0483e314c9fcb4f72ee1b615')
sha256sums_x86_64=('3ee7dff655e8bfa3f5dc74b0e7e23c71ebfbf1172de13c79116e33f972591e2b')
sha256sums_aarch64=('3b7a8a9ab96b74bac85f8fe6125be26ee1e8010b25bc1972b7bdf3b71422a2bf')

package() {
  bsdtar -xf data.tar.zst -C "$pkgdir"
  chmod -R u+rwX,go+rX,go-w "$pkgdir/usr"
  install -Dm644 "LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
