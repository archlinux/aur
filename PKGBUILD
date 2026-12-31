# Maintainer: safalski serena@safallama.com.np
pkgname=rawdogg-bin
pkgver=0.0.4
pkgrel=1
pkgdesc="Nepali typing trainer. No IME, no translation layer."
arch=('x86_64')
url="https://github.com/RyuZinOh/rawdogg"
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'libxkbcommon' 'xkeyboard-config' 'sqlite' 'noto-fonts' 'gcc-libs' 'glibc')
provides=('rawdogg')
conflicts=('rawdogg')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver-x86_64.tar.gz")
sha256sums=('2fd14b70c1a225120dbf097d999c722752e9b7db9c03fda4059e9a272df866f8')

package() {
  cp -r "$srcdir/usr" "$pkgdir/"
}
