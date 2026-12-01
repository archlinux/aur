# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sysknife-bin
pkgver=0.31.0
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
sha256sums_x86_64=('a5b01b38b2844c9e9f4da4155203748ae9773e463794a21d1a23fda540509ecd'
                   '632c5e1ea805fcdac3f790ab1ff994736e4f013065c1182fcbb67b0b20e5ac84')
sha256sums_aarch64=('61b60585d0c2955e664dc16bb51904cbd6564d13c60ca862b43135ddd590abe8'
                    '0fe0da9a3387afdf8e3415bdbecc489d0c48a5d258ebd54e45a24a3b49c9a0a0')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}-sysknife-daemon-v${pkgver}" "${pkgdir}/usr/bin/sysknife-daemon"
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}-sysknife-v${pkgver}" "${pkgdir}/usr/bin/sysknife"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
