# Maintainer: safalski serena@safallama.com.np
pkgname=rawdogg-bin
pkgver=0.0.3
pkgrel=1
pkgdesc="Nepali typing trainer. No IME, no translation layer."
arch=('x86_64')
url="https://github.com/RyuZinOh/rawdogg"
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'libxkbcommon' 'xkeyboard-config' 'sqlite' 'noto-fonts' 'gcc-libs' 'glibc')
provides=('rawdogg')
conflicts=('rawdogg')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver-x86_64.tar.gz")
sha256sums=('dee5ecd0f43239de938c42a0b008fbeed814b7bdc2ddd7f1429795318ecc30fb')

package() {
  cp -r "$srcdir/usr" "$pkgdir/"
}
