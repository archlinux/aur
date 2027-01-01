# Maintainer: missercatos <catos@misser.top>

pkgname=fcitx5-latexinput
pkgver=1.0.1
pkgrel=1
pkgdesc="Global LaTeX math symbol input mode for Fcitx5 (Ctrl+Shift+L, L+ preedit)"
arch=('x86_64' 'aarch64')
url="https://github.com/missercatos/fcitx5-latexinput"
license=('GPL-3.0-or-later')
depends=('fcitx5>=5.1.25')
makedepends=('cmake' 'pkgconf')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('b4f4ef96454d01f47a2209f1de06ba3aec01cf78925589ea07248667a2681971')

build() {
  cmake -S "$pkgname-$pkgver" -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_INSTALL_DATADIR=share
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
