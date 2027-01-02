# Maintainer: n0yd <deehark87 at gmail dot com>
pkgname=car-mod-maker-bin
pkgver=0.1.8
pkgrel=1
pkgdesc='Make car mods for GT3 Revisited and GT4 Revisited from a 3D model, by pointing and clicking'
arch=('x86_64')
url='https://github.com/sxdot/car-mod-maker'
license=('LGPL-3.0-or-later' 'MIT')
depends=('glibc' 'hicolor-icon-theme' 'xdg-utils')
optdepends=('blender: make new cars from 3D models (4.2 or newer)'
            'gt3-revisited-bin: gt3tool, for donor cars and building GT3 mods'
            'gt4-revisited-bin: gt4tool, for donor cars and building GT4 mods'
            'ffmpeg: engine sounds from files other than plain WAV'
            'chromium: show the app in a window of its own')
provides=("car-mod-maker=$pkgver")
conflicts=('car-mod-maker')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/car-mod-maker-$pkgver-linux-x86_64.tar.gz"
        "car-mod-maker-$pkgver.svg::https://raw.githubusercontent.com/sxdot/car-mod-maker/v$pkgver/carmaker/web/icon.svg"
        'car-mod-maker.desktop')
sha256sums=('59cb0a751761c4c3bd80e2b5153a1e8155b9a45c998d4640666e44c8805c2766'
            '7ad842033e4c292c7cb04369caa14d260075334103b2a211ea78ad994b682f5a'
            'f3da7367543530681e05188c8778a066c50100c927a3b0f493978091f50054cc')

# The release is a PyInstaller folder that brings its own Python, so the program must stay beside _internal.
package() {
  cd "$srcdir"
  install -d "$pkgdir/opt" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership car-mod-maker "$pkgdir/opt/car-mod-maker"
  chmod -R u+rwX,go+rX,go-w "$pkgdir/opt/car-mod-maker"
  ln -s /opt/car-mod-maker/car-mod-maker "$pkgdir/usr/bin/car-mod-maker"

  install -Dm644 car-mod-maker.desktop "$pkgdir/usr/share/applications/car-mod-maker.desktop"
  install -Dm644 "car-mod-maker-$pkgver.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/car-mod-maker.svg"

  cd car-mod-maker/_internal
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE COPYING licenses/*
}
