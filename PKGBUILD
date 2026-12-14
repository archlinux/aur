# Maintainer: safalski <https://git.safallama.com.np/safalski>
pkgname=jankk-bin
_pkgname=jankk
pkgver=0.1.5
pkgrel=1
pkgdesc="A GBA game launcher and emulator frontend built with Qt and mGBA (prebuilt)"
arch=('x86_64')
url="https://github.com/safalski/_jankk"
license=('GPL-3.0-only')
depends=('qt6-base' 'qt6-declarative' 'qt6-multimedia-ffmpeg' 'qt6-svg' 'qt6-shadertools' 'libmgba' 'lua')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname-$pkgver-x86_64.tar.gz::https://github.com/safalski/_jankk/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64.tar.gz")
sha256sums=('a61f874c5d1a1c95413eada67e5335ef16b5797f7fbac6752247d0bd7878f7cc')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"
}
