# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ffcvt-bin
pkgver=1.15.0
pkgrel=1
pkgdesc="ffmpeg convert wrapper tool"
arch=('x86_64')
url="https://github.com/suntong/ffcvt"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/suntong/ffcvt/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ffcvt_${pkgver}_linux_amd64.tar.gz")
sha256sums=('45c7c6c886159b026ac8f7555d850225d019350bbedf1c921828115f9db6dab3')
sha256sums_x86_64=('bbf150ac5a5ca5bb38c9884e219a92b2758b2b6f3c39c3eaa171319fcce07516')

package() {
  install -Dm755 "ffcvt_${pkgver}_linux_amd64/ffcvt" "${pkgdir}/usr/bin/ffcvt"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
