# Maintainer: Ian Vidricksen <luftwafflez09 at gmail dot com>

pkgname=ceazip
pkgver=0.2.0
pkgrel=1
pkgdesc='File and archive manager: a C++/Qt 6 rewrite of PeaZip'
arch=('x86_64' 'aarch64')
url='https://github.com/luftwafflezz/CeaZip'
# CeaZip: LGPL-3.0-or-later. The PEA key derivation it translated: Zlib.
license=('LGPL-3.0-or-later' 'Zlib')
# 7zip: run, not linked.
# qt6-svg: icon themes drawn in SVG (Breeze), for the toolbar and menus.
# glib2: the file managers' menu plugins link it.
depends=('qt6-base' 'qt6-svg' 'glib2' 'botan' 'zlib' '7zip' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'glibc')
makedepends=('cmake' 'ninja')
# qt6-imageformats: the image tools' tests on TIFF images.
checkdepends=('desktop-file-utils' 'appstream' 'qt6-imageformats')
optdepends=('zstd: Zstandard files'
            'brotli: Brotli files'
            'unace: ACE archives'
            'upx: UPX-packed programs'
            'zpaq: ZPAQ archives (AUR)'
            'qt6-imageformats: the image tools on TIFF images')
# Replaces the earlier ceazip-git package.
conflicts=('ceazip-git')
replaces=('ceazip-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('62453c336cd85d0e8b75aab1ad0d924498bc20eb86de000a0270770dc216da5f')

build() {
  cmake -S "CeaZip-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_DOCDIR=share/doc/$pkgname \
    -Wno-dev
  cmake --build build
}

check() {
  # Window tests run without a display; those needing 7-Zip find it on PATH.
  QT_QPA_PLATFORM=offscreen ctest --test-dir build --output-on-failure -j"$(nproc)" --timeout 400
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "CeaZip-$pkgver"/LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
  install -Dm644 "CeaZip-$pkgver"/NOTICE -t "$pkgdir"/usr/share/licenses/$pkgname/
  cp -r "CeaZip-$pkgver"/LICENSES "$pkgdir"/usr/share/licenses/$pkgname/
}
