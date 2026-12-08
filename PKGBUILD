# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=go-whisper-bin
pkgver=0.0.46
pkgrel=1
pkgdesc="Speech-to-text server and CLI using whisper.cpp"
arch=('x86_64' 'aarch64')
url="https://github.com/mutablelogic/go-whisper"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mutablelogic/go-whisper/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/gowhisper-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/gowhisper-linux-arm64")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('a3f8de25affabc01c2f36270d31f89ee25ef5eedd8bfb94c39a924afb23df388')
sha256sums_aarch64=('3672c333cba7537a2e02578a11aa0bf94c413052138f1a6bcfb4788770a09875')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/gowhisper"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
