# Maintainer: Antônio Breno <coisasaletaorias@gmail.com>

pkgname=melodeon
pkgver=0.6.0
pkgrel=1
pkgdesc='Remote control for Lyrion Music Server'
arch=('x86_64' 'aarch64')
url='https://github.com/CDrummond/melodeon'
license=('GPL-3.0-only')
depends=(
  'qt6-base'
  'qt6-svg'
  'qt6-webengine'
)
optdepends=(
  'qt6-wayland: native Wayland support'
)
makedepends=(
  'cmake'
  'ninja'
)
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
source=("$url/releases/download/$pkgver/$pkgname-$pkgver.tar.bz2")
sha256sums=('9f26d8956b15e0536dcf4e6c79bbbffce3e16af92e63058667e15dc5a634ba28')

build() {
  cmake -S "$pkgname-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

check() {
  desktop-file-validate "$pkgname-$pkgver/linux/melodeon.desktop"
  appstreamcli validate --no-net "$pkgname-$pkgver/linux/melodeon.metainfo.xml"
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
