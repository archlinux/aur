# Maintainer: Snoopey <thomas dot h dot f dot wright at gmail dot com>
# Stable DEBs from the signed Anarlog update feed.
pkgname=anarlog-bin
pkgver=2.0.16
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
_asset_x86_64=01M9SJHK4ZAG0DKJY5S42CK6X5
source_x86_64=("anarlog-${pkgver}-x86_64.deb::https://cdn.crabnebula.app/asset/${_asset_x86_64}")
_asset_aarch64=01M9SJJ0VBR3CBX37R98GYQ1M2
source_aarch64=("anarlog-${pkgver}-aarch64.deb::https://cdn.crabnebula.app/asset/${_asset_aarch64}")
sha256sums=('ba9cc3a7e074c5cfe3985d6956f24c9f7575592a0483e314c9fcb4f72ee1b615')
sha256sums_x86_64=('7269930c56d7073e0c9666b146d78d87260a059236a5ab65b557683ff90b88e3')
sha256sums_aarch64=('640e6043c6fa3821764d3127c1dd48d4ca637c1dfb12139283f61c6eea5e5a36')

package() {
  bsdtar -xf data.tar.zst -C "$pkgdir"
  chmod -R u+rwX,go+rX,go-w "$pkgdir/usr"
  install -Dm644 "LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
