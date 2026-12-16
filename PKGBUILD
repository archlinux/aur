# Maintainer: mdmrk <mariodavo.20@gmail.com>

pkgname=cineo-bin
pkgver=1.13.3
pkgrel=1
pkgdesc="Native media center for Stremio-protocol addons (prebuilt release)"
arch=('x86_64')
url="https://github.com/mdmrk/cineo"
license=('MIT' 'LGPL-2.1-or-later' 'Apache-2.0' 'BSD-2-Clause' 'FTL' 'ISC' 'MPL-1.1' 'OFL-1.1' 'Zlib')
depends=(
  'alsa-lib'
  'fontconfig'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libpulse'
  'libva'
)
optdepends=(
  'pipewire-alsa: audio through PipeWire'
  'xdg-utils: open stremio:// and cineo:// links'
)
provides=("cineo=$pkgver")
conflicts=('cineo')
options=('!strip' '!debug')
source=(
  "cineo-$pkgver.gz::$url/releases/download/v$pkgver/cineo-x86_64-linux.gz"
  "cineo-$pkgver.png::$url/releases/download/v$pkgver/cineo.png"
  "cineo-licenses-$pkgver.zip::$url/releases/download/v$pkgver/cineo-licenses.zip"
  'cineo.desktop'
)
sha256sums=(
  '36cfadac2b1af19b425ecb8b381b5799fc7c4d7ea2afb5212208d34be9842eb6'
  '9a06cfd88c63d0a4e19406806f9edf568bac413e01f8206d4a5cfaa520562ea9'
  'cfe899891373bbd202536bcd08c21c2c93da397a15ef689ea82353ca901098e8'
  '43c5ee6450e42cc7b7d79dece751bbc8400b7720b7fb8a7537ee8e01c370b460'
)

package() {
  install -Dm755 "cineo-$pkgver" "$pkgdir/usr/bin/cineo"
  install -Dm644 "cineo-$pkgver.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/cineo.png"
  install -Dm644 cineo.desktop "$pkgdir/usr/share/applications/cineo.desktop"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" cineo-licenses/*
}
