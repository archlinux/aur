# Maintainer: Snoopey <thomas dot h dot f dot wright at gmail dot com>
# Stable DEBs from the signed Anarlog update feed.
pkgname=anarlog-bin
pkgver=2.0.13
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
_asset_x86_64=01M9G93C9HGTMBJ4V0ZAQ9Q5SY
source_x86_64=("anarlog-${pkgver}-x86_64.deb::https://cdn.crabnebula.app/asset/${_asset_x86_64}")
_asset_aarch64=01M9G93VRA1RWQZ1PADY09E51A
source_aarch64=("anarlog-${pkgver}-aarch64.deb::https://cdn.crabnebula.app/asset/${_asset_aarch64}")
sha256sums=('ba9cc3a7e074c5cfe3985d6956f24c9f7575592a0483e314c9fcb4f72ee1b615')
sha256sums_x86_64=('d7cb140f257147c674b986f0f8301e6964023a91901a57be55b43a2d05986704')
sha256sums_aarch64=('72ff247910becd933e65b7666a4f200eafc54a7e8adf79bfac7661cc500d7d9f')

package() {
  bsdtar -xf data.tar.zst -C "$pkgdir"
  chmod -R u+rwX,go+rX,go-w "$pkgdir/usr"
  install -Dm644 "LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
