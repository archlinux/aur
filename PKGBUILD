# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=telltale-bin
_pkgname=telltale
pkgver=0.11.0
pkgrel=1
pkgdesc="DNS resolver and ad blocker that explains every answer"
arch=('x86_64' 'aarch64')
url="https://github.com/paimonsoror/telltaledns"
license=('MIT OR Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE-MIT::https://raw.githubusercontent.com/paimonsoror/telltaledns/v${pkgver}/LICENSE-MIT"
        "${_pkgname}-${pkgver}-LICENSE-APACHE::https://raw.githubusercontent.com/paimonsoror/telltaledns/v${pkgver}/LICENSE-APACHE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/telltale-x86_64-linux")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/telltale-aarch64-linux")
sha256sums=('66f7b38e2ff61ec4928cdbba1ef4588986ff903ad85d90756c9dad1e87d9e5b3'
            'cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('d529d2d7943771bfbb3bac9d5bce1ab3e9bf75eb07242603fd70dad21cf81316')
sha256sums_aarch64=('176964330f4bd9db81a26b55f950f727c41d34d2028ea6917cfa32d8f225c2ad')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/telltale"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
