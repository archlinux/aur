# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tparse-bin
pkgver=0.20.1
pkgrel=1
pkgdesc="Summarize go test output"
arch=('x86_64' 'aarch64')
url="https://github.com/mfridman/tparse"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mfridman/tparse/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/tparse_linux_x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/tparse_linux_arm64")
sha256sums=('285c7b2eb9b0db7c6dfa5a1910ade5beede8338583adb7f6506d69d5e3920b64')
sha256sums_x86_64=('35db6183cb64e38cb957ada4d24a797913a414498ff0270fcb33738a8a879574')
sha256sums_aarch64=('cd977fe02d434e1f46ed13a9454c7209acd2bb9c4fd2fac19edb98660c67e7a7')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/tparse"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
