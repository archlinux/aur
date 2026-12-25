# Maintainer: Runnytu < runnytu at gmail dot com >
# Old Maintainer: Hyacinthe Cartiaux <hyacinthe.cartiaux@free.fr>
# Contributor: korjjj <korjjj+aur[at]gmail[dot]com>

pkgname=dynamips
pkgver=0.2.26
pkgrel=1
pkgdesc='Cisco router emulator.'
arch=('i686' 'x86_64')
url='https://github.com/GNS3/dynamips'
license=('GPL2')
groups=('gns3')
depends=('libpcap' 'elfutils')
makedepends=('cmake')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/GNS3/${pkgname}/archive/v${pkgver}.tar.gz")
sha512sums=('b53ffc45785ec0f2b783e87be842364ac61cbb6ee219b735ad6c95c0b5a78a099122d6d0c128dd88742e710832ba1263ee86155642e5355032eb58dce4daf3dd')

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  sed -i 's/cmake_minimum_required ( VERSION 2.8 )/cmake_minimum_required ( VERSION 3.5 )/' CMakeLists.txt
  sed -i 's/cmake_policy ( VERSION 2.8 )/cmake_policy ( VERSION 3.5 )/' CMakeLists.txt
}

build() {
  if test ${CARCH} == x86_64; then
    export DYNAMIPS_ARCH=amd64
  fi
  cd ${srcdir}/${pkgname}-${pkgver}
  cmake ./ -DCMAKE_INSTALL_PREFIX:PATH=/usr
}

package() {
  cd ${srcdir}/${pkgname}-${pkgver}
  make DESTDIR=${pkgdir} install
  install -Dm644 ${srcdir}/${pkgname}-${pkgver}/COPYING ${pkgdir}/usr/share/licenses/${pkgname}/COPYING
}
