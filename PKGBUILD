# Maintainer: safalski serena@safallama.com.np
pkgname=rawdogg-bin
pkgver=0.0.2
pkgrel=1
pkgdesc="Nepali typing trainer. No IME, no translation layer."
arch=('x86_64')
url="https://github.com/RyuZinOh/rawdogg"
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'libxkbcommon' 'xkeyboard-config' 'sqlite' 'noto-fonts' 'gcc-libs' 'glibc')
provides=('rawdogg')
conflicts=('rawdogg')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver-x86_64.tar.gz")
sha256sums=('1f82c1a46aab7ca660cc2093db5f9827d96ab5a7d1f551805761884a5d16e53c')

package() {
  cp -r "$srcdir/usr" "$pkgdir/"
}
