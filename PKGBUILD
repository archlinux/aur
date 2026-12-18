# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mikochi-bin
pkgver=1.14.2
pkgrel=1
pkgdesc="Minimalist file manager with streaming"
arch=('x86_64' 'aarch64')
url="https://github.com/zer0tonin/Mikochi"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/zer0tonin/Mikochi/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mikochi-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mikochi-${pkgver}-linux-arm64.tar.gz")
sha256sums=('2cfc9c30b4527ad08484262900f67ec8ac937d24b916b103e334973bcda78620')
sha256sums_x86_64=('6884aff3653160a88f7185ebc631efdc211feb342228084d98a843bdc042ee42')
sha256sums_aarch64=('a9ac1231889cc4c8023280da4a621057d25089ff1787e1b1aee6fc0374b168cc')

package() {
  install -Dm755 "./mikochi-${pkgver}/mikochi" "${pkgdir}/usr/bin/mikochi"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
