# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=patinae-bin
pkgver=0.5.5
pkgrel=1
pkgdesc="Fast, programmable molecular viewer"
arch=('x86_64' 'aarch64')
url="https://github.com/zmactep/patinae"
license=('BSD-3-Clause')
depends=('fontconfig' 'glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/zmactep/patinae/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/patinae-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/patinae-linux-arm64.tar.gz")
sha256sums=('d1c8735df7645749dc7a8d19dfc98b1c10406920aa09ba38a532b3971ae18906')
sha256sums_x86_64=('adb9772395c3fa259225d5c73b481e58497800f9dda176f51aa7e7bc8962f679')
sha256sums_aarch64=('2a4e70ba27b258ac4f9af17992417bc228814e4e1e3d3ab2f7e0253676682c98')

package() {
  install -Dm755 "patinae" "${pkgdir}/usr/bin/patinae"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
