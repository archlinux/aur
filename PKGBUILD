# Maintainer: Amir Zarrinkafsh <nightah at me dot com>
pkgname=pam_authelia-bin
_pkgname=pam_authelia
pkgver=0.2.0
pkgrel=1
pkgdesc="PAM module that delegates authentication (including 2FA) to an Authelia server. Pre-compiled."
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/authelia/pam"
license=('Apache-2.0')
depends=('pam')
provides=("${_pkgname}")
conflicts=(
  "${_pkgname}"
  "${_pkgname}-git"
)

source_x86_64=("https://github.com/authelia/pam/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("https://github.com/authelia/pam/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-linux-arm64.tar.gz")
source_armv7h=("https://github.com/authelia/pam/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-linux-arm.tar.gz")

sha256sums_x86_64=('98b7639b78a02ba9d65d767c2dcdc7bd39f9d5f36e6713717f8693639d0300a7')
sha256sums_aarch64=('1f0cfe5622280491670beeb54e2968d72c7c1fa6eeea6251c505bc1939494500')
sha256sums_armv7h=('df134eb64a4c030412e0ce41f4ee03e1c578104e34681f4a9d5db16b01cdfc49')

package() {
  install -Dm755 "${srcdir}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm755 "${srcdir}/${_pkgname}.so" "${pkgdir}/usr/lib/security/${_pkgname}.so"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
