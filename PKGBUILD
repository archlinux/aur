# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=entire-brain-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Memory layer for your Git repository"
arch=('x86_64' 'aarch64')
url="https://github.com/entireio/entire-brain"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/entireio/entire-brain/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/entire-brain_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/entire-brain_${pkgver}_linux_arm64.tar.gz")
sha256sums=('7e763e0342febb10b46d5ea3d513c7d07a59dc09be3c508d01de899b6086fe25')
sha256sums_x86_64=('2e6c8cb2f534405c8a2838c93523522809bd334aff75e321f245ef387ee3b770')
sha256sums_aarch64=('6c8514364e992330419437a8e3a495c68771b573feca968720697c4e7ddd8aaf')

package() {
  install -Dm755 "entire-brain" "${pkgdir}/usr/bin/entire-brain"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
