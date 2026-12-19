# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=soapyredpitaya
pkgver=0.1.2
pkgrel=1
pkgdesc="SoapySDR plug-in for the Red Pitaya SDR transceiver"
arch=('x86_64' 'aarch64')
url="https://github.com/pothosware/SoapyRedPitaya"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'soapysdr')
makedepends=('cmake')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/soapy-redpitaya-${pkgver}.tar.gz")
sha256sums=('ccf2eef151652690fea6bd145af843332fa753a5aae9c7fa5147a5b60a72a33c')

build() {
  cmake -B build -S "SoapyRedPitaya-soapy-redpitaya-${pkgver}" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm644 "SoapyRedPitaya-soapy-redpitaya-${pkgver}"/{README.md,Changelog.txt} \
    -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
