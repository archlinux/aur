# Maintainer: outrage

pkgname=horizon-atlas-bin
pkgver=0.3.17
pkgrel=1
pkgdesc='Offline launcher for Horizon, a Minecraft: Java Edition 26.3 rewrite in Rust (prebuilt release)'
arch=('x86_64')
url='https://github.com/nezbut/horizon-atlas'
license=('LGPL-3.0-only')
depends=(
  'gcc-libs'
  'hicolor-icon-theme'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
)
options=('!strip')
_tag="launcher@${pkgver}"
source=(
  "horizon-launcher-linux-x86_64.tar.gz::https://github.com/nezbut/horizon-atlas/releases/download/${_tag}/horizon-launcher-linux-x86_64.tar.gz"
  "horizon-launcher.desktop::https://raw.githubusercontent.com/nezbut/horizon-atlas/${_tag}/packaging/linux/horizon-launcher.desktop"
  "horizon.svg::https://raw.githubusercontent.com/nezbut/horizon-atlas/${_tag}/docs/media/brand/icon.svg"
  "horizon-256.png::https://raw.githubusercontent.com/nezbut/horizon-atlas/${_tag}/docs/media/icon-256.png"
  "LICENSE::https://raw.githubusercontent.com/nezbut/horizon-atlas/${_tag}/LICENSE"
)
sha256sums=('9399ded64658c64d442eb745108fc58fe829aaf608d281c1da54a1f647af6841'
            '436447e5ce86e144d744cf8f0e57aaeb2fe7f16e35cf62f4a3c7a56b0b0ddf31'
            '2a8c0871ae8a1fc4d3be47c8ce187ee5411d9553da241411ddd7e75c61373eb3'
            'ea0342f288a76d3c4a767dbae77fcb72463d0e6850fe3bd4cbe01384054d50e0'
            'e3a994d82e644b03a792a930f574002658412f62407f5fee083f2555c5f23118')

package() {
  install -Dm755 horizon-launcher "$pkgdir/usr/bin/horizon-launcher"
  ln -s horizon-launcher "$pkgdir/usr/bin/horizon-atlas"

  install -Dm644 horizon-launcher.desktop "$pkgdir/usr/share/applications/horizon-launcher.desktop"
  install -Dm644 horizon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/horizon.svg"
  install -Dm644 horizon-256.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/horizon.png"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
