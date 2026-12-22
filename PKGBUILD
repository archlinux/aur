# Maintainer: safalski serena@safallama.com.np
pkgname=rawdogg
pkgver=0.0.2
pkgrel=1
pkgdesc="Nepali typing trainer. No IME, no translation layer."
arch=('x86_64')
url="https://github.com/RyuZinOh/rawdogg"
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'libxkbcommon' 'xkeyboard-config' 'sqlite' 'noto-fonts' 'gcc-libs' 'glibc')
makedepends=('git' 'cmake' 'ninja')
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('ef18df30e0c882d1866cbb1711cb8fb5d07f3422ace41a677a14e9d3e9614a93')

build() {
  cmake -S "$pkgname" -B build -G Ninja -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -Wno-dev
  cmake --build build
}

package() {
  install -Dm755 build/rawdogg "$pkgdir/usr/bin/rawdogg"
  install -Dm644 "$pkgname/rawdogg.desktop" "$pkgdir/usr/share/applications/rawdogg.desktop"
  install -Dm644 "$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
