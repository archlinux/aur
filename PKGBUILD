# Maintainer: Boris Barbulovski <bbarbulovski@gmail.com>
pkgname=ncompare
pkgver=0.8.0
pkgrel=1
pkgdesc="Visual file and folder comparison and synchronization tool written in Qt."
arch=('x86_64' 'i686')
url="https://github.com/bokic/ncompare"
license=('MIT')
depends=('qt6-base' 'qt6-svg' 'textparser' 'curl' 'libssh' 'libarchive' 'hicolor-icon-theme' 'libstdc++' 'glibc' 'libgcc')
makedepends=('cmake' 'ninja')
options=(!debug strip)

source=($pkgname-$pkgver.tar.gz::"https://github.com/bokic/ncompare/archive/${pkgver}.tar.gz")
sha512sums=("834123614ad8e840ebd4bdc01d18acd1defd6c9312f38550176a12b65cee379b2bdfb0bc24c3f0749d5fcbb1ee595dbaebb17c9b767d8d5f90e8e426f8ac9d34")

build() {
  cmake -G Ninja -S "${srcdir}/${pkgname}-${pkgver}" -B "build" -DCMAKE_INSTALL_PREFIX="/usr" -DCMAKE_BUILD_TYPE=Release -DNCOMPARE_VERSION="${pkgver}"
  cmake --build "build"
}

package() {
  DESTDIR="${pkgdir}" cmake --install "build"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
