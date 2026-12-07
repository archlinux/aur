# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sysknife-bin
pkgver=0.32.1
pkgrel=1
pkgdesc="Approval-gated AI administration for Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/lacs-project/sysknife"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/lacs-project/sysknife/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64-sysknife-daemon-v${pkgver}::${_dl}/sysknife-daemon-v${pkgver}-linux-x86_64"
            "${pkgname}-${pkgver}-x86_64-sysknife-v${pkgver}::${_dl}/sysknife-v${pkgver}-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64-sysknife-daemon-v${pkgver}::${_dl}/sysknife-daemon-v${pkgver}-linux-aarch64"
            "${pkgname}-${pkgver}-aarch64-sysknife-v${pkgver}::${_dl}/sysknife-v${pkgver}-linux-aarch64")
sha256sums=('1c2ca74f06af306be5d655f7456a0e507482d985ca297f1e3053a14530fb531a')
sha256sums_x86_64=('b8480d760ed36203e78d8a206be323bfdfafdd383ef41bee41f8c66bb4516549'
                   'b100165e0e51fd3cb68b9f10597d6e5210080d9cf252b74bbeafdb7ad9dd126c')
sha256sums_aarch64=('09f0d7aa45adc02f4add09ad37f695166e798c6b4ef222cb53c7752eb32be440'
                    '81a9a260d89072ad94d13660515bafa2b9faa074198309089cfb77dd8c2c802e')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}-sysknife-daemon-v${pkgver}" "${pkgdir}/usr/bin/sysknife-daemon"
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}-sysknife-v${pkgver}" "${pkgdir}/usr/bin/sysknife"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
