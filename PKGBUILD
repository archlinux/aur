# Maintainer: safalski serena@safallama.com.np
pkgname=rawdogg
pkgver=0.0.4
pkgrel=1
pkgdesc="Nepali typing trainer. No IME, no translation layer."
arch=('x86_64')
url="https://github.com/RyuZinOh/rawdogg"
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'libxkbcommon' 'xkeyboard-config' 'sqlite' 'noto-fonts' 'gcc-libs' 'glibc')
makedepends=('git' 'cmake' 'ninja')
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('bf43f0d6bc247b03c6495d9f32cb38f86d040456da62e986db50981163f357b1')

build() {
  cmake -S "$pkgname" -B build -G Ninja -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -Wno-dev
  cmake --build build
}

package() {
  install -Dm755 build/rawdogg "$pkgdir/usr/bin/rawdogg"
  install -Dm644 "$pkgname/rawdogg.desktop" "$pkgdir/usr/share/applications/rawdogg.desktop"
  install -Dm644 "$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
