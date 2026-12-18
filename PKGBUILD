# Maintainer: nizne <nizne at outlook dot com>
# SPDX-License-Identifier: 0BSD
_pkgname=agy-powertools
pkgname=agy-powertools-bin
pkgver=2.20.9
pkgrel=1
pkgdesc='UI enhancements and local usage telemetry for Google Antigravity'
arch=('any')
url='https://github.com/WhiteBr1ck/agy-powertools'
license=('MIT AND Apache-2.0 AND Zlib')
depends=('antigravity>=2.33' 'nodejs>=22.13' 'sh')
optdepends=('libsecret: Secret Service integration for multiple accounts')
provides=("${_pkgname}=${pkgver}")
conflicts=('agy-powertools' 'agy-powertools-git' 'agy-powertools-beta')
install=agy-powertools.install
source=("${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}.zip"
        'agy-powertools.sh'
        'LICENSE')
sha256sums=('fe23ffb7d5ae13534ef45cad9d397b658d8459c85c840db31469eabc2adcf67b'
            '56a8f8511e416a93ed6a08f260c9be3a0332513ca41624151ff460aca1cf0ef5'
            '0db3336be1d50c18d8d0f844a996cdddaf66a018dbdee58ab94933c1c6ffc2e9')

package() {
  local _payload="${pkgdir}/usr/share/${_pkgname}"
  local _licenses="${pkgdir}/usr/share/licenses/${pkgname}"

  install -d "$_payload"
  cp -R -- "${_pkgname}-v${pkgver}/." "$_payload/"
  install -Dm755 agy-powertools.sh "${pkgdir}/usr/bin/${_pkgname}"

  install -Dm644 -t "$_licenses" "$_payload/LICENSE" "$_payload/lib/vendor/"*.txt
  install -Dm644 LICENSE "${_licenses}/LICENSE-0BSD"
}
