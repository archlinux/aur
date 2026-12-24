# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sysknife-bin
pkgver=0.33.0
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
sha256sums_x86_64=('a41e5a08ba37447def3a75f1834b4ea5b3e67ea2d275e7aa20a32fa747a8b1aa'
                   '45004f5f0c2474d7189757285a2767983a23473713b21261ce606ed15e1dc4e4')
sha256sums_aarch64=('e7cf9dd5eb90c090b958ee1bbb03104a89d915591c9a5c72f87ef634bb540855'
                    '6ce183859c498c732c6971cffe312e08b2b2b211a01467ff1bb1b41bf43f49bd')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}-sysknife-daemon-v${pkgver}" "${pkgdir}/usr/bin/sysknife-daemon"
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}-sysknife-v${pkgver}" "${pkgdir}/usr/bin/sysknife"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
