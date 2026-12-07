# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=strypt-bin
_pkgname=strypt
pkgver=0.3.0
pkgrel=1
pkgdesc="Remove metadata such as EXIF, GPS and author names from photos, documents, audio and video"
arch=('x86_64' 'aarch64')
url="https://github.com/fadehack/strypt"
license=('MIT OR Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE-MIT::https://raw.githubusercontent.com/fadehack/strypt/v${pkgver}/LICENSE-MIT"
        "${_pkgname}-${pkgver}-LICENSE-APACHE::https://raw.githubusercontent.com/fadehack/strypt/v${pkgver}/LICENSE-APACHE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/strypt-${pkgver}-x86_64-unknown-linux-musl")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/strypt-${pkgver}-aarch64-unknown-linux-musl")
sha256sums=('82177f46aad17cf11bf034f4c0f7014a8cc8c57f159f9a3c809695da2c6c6bdd'
            'cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('fc60ef285d803141ce8e29c1a246d2813a4a9167c54fb53458a59559c8e07d68')
sha256sums_aarch64=('020fb0711abea816becf5d86293a55d1f520d680ea8f5e6f3855fd7b6b39eb2a')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/strypt"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
