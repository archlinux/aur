# Maintainer: Boris Brock <gabrielborisbrock@gmail.com>
pkgname=rawpower-bin
pkgver=0.8.0
pkgrel=1
pkgdesc='Fast RAW photo editor that develops photos on the graphics card (prebuilt)'
arch=('x86_64')
url='https://github.com/BorisBrock/RawPower'
license=('AGPL-3.0-only' 'MIT' 'LGPL-2.1-only' 'BSD-3-Clause')
# The app is built with OpenSSL 3.
depends=('gcc-libs' 'glibc' 'hicolor-icon-theme' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon'
         'libxkbcommon-x11' 'openssl-3' 'vulkan-icd-loader' 'wayland' 'xdg-desktop-portal')
optdepends=('lensfun: database for the correction of lenses')
provides=('rawpower')
conflicts=('rawpower')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/RawPower-$pkgver-linux-x64.tar.gz")
sha256sums=('7f7e338620ab938866fd0ff1fcf432496a577cd0aacd982147f75f8cf06f53e0')

package() {
  cd "RawPower-$pkgver-linux-x64"
  # The app looks for the library in its own folder.
  install -Dm755 raw-power -t "$pkgdir/usr/lib/raw-power"
  install -Dm644 libwebgpu_dawn.so -t "$pkgdir/usr/lib/raw-power"
  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/raw-power/raw-power "$pkgdir/usr/bin/raw-power"
  install -Dm644 raw-power.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 raw-power.png -t "$pkgdir/usr/share/icons/hicolor/512x512/apps"
  install -Dm644 LICENSE licenses/* -t "$pkgdir/usr/share/licenses/$pkgname"
}
