# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rtl-ais
pkgver=0.3.r78.gd84764b
pkgrel=1
_commit=d84764bd20d93de68d3275e4914f897adfb353cc
pkgdesc="AIS ship position receiver and decoder for RTL-SDR dongles"
arch=('x86_64' 'aarch64')
url="https://github.com/dgiardini/rtl-ais"
license=('GPL-2.0-or-later')
depends=('glibc' 'rtl-sdr')
source=("${pkgname}-${_commit}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('d22ade5732eb611ab21a7b80a3278793a47a12bd77d8174d051a43a761c8e269')

build() {
  cd "${pkgname}-${_commit}"
  make
}

package() {
  cd "${pkgname}-${_commit}"
  install -Dm755 rtl_ais -t "${pkgdir}/usr/bin"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
