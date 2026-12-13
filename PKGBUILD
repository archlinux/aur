# Maintainer: Snoopey <thomas dot h dot f dot wright at gmail dot com>
# Stable DEBs from the signed Anarlog update feed.
pkgname=anarlog-bin
pkgver=2.0.15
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
_asset_x86_64=01M9QHB1R4314TY86TCQSX8PHZ
source_x86_64=("anarlog-${pkgver}-x86_64.deb::https://cdn.crabnebula.app/asset/${_asset_x86_64}")
_asset_aarch64=01M9QHBFFF7683S8EDGG1YDKWR
source_aarch64=("anarlog-${pkgver}-aarch64.deb::https://cdn.crabnebula.app/asset/${_asset_aarch64}")
sha256sums=('ba9cc3a7e074c5cfe3985d6956f24c9f7575592a0483e314c9fcb4f72ee1b615')
sha256sums_x86_64=('59e813b149aa33781aaa80597ad89185ab9077e06ae724d2e3179359ca62fdeb')
sha256sums_aarch64=('a4f5e624bc4a7a934230b9bb2d72361d047563b22847e6ed64aeb1fd1bc1b524')

package() {
  bsdtar -xf data.tar.zst -C "$pkgdir"
  chmod -R u+rwX,go+rX,go-w "$pkgdir/usr"
  install -Dm644 "LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
