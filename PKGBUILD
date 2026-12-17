# Maintainer: Snoopey <thomas dot h dot f dot wright at gmail dot com>
# Stable DEBs from the signed Anarlog update feed.
pkgname=anarlog-bin
pkgver=2.0.19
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
_asset_x86_64=01MA215V2RTM0R98FSMY4SJBFV
source_x86_64=("anarlog-${pkgver}-x86_64.deb::https://cdn.crabnebula.app/asset/${_asset_x86_64}")
_asset_aarch64=01MA216AZDTQKMAX8ZSMJEYC4W
source_aarch64=("anarlog-${pkgver}-aarch64.deb::https://cdn.crabnebula.app/asset/${_asset_aarch64}")
sha256sums=('ba9cc3a7e074c5cfe3985d6956f24c9f7575592a0483e314c9fcb4f72ee1b615')
sha256sums_x86_64=('e6edda0c0a6cfb1065d616c8f686188d2f2d22202324029c638287c36c6c6e81')
sha256sums_aarch64=('4531f7a4ea4a9df7672c230a4d01e6f32a52e74865d362fbcbe3463184d50bf4')

package() {
  bsdtar -xf data.tar.zst -C "$pkgdir"
  chmod -R u+rwX,go+rX,go-w "$pkgdir/usr"
  install -Dm644 "LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
