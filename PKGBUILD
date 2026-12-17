# Maintainer: nizne <nizne at outlook dot com>
# SPDX-License-Identifier: 0BSD
_pkgname=agy-powertools
pkgname=agy-powertools-beta
pkgver=2.20.0beta.12
pkgrel=1
_upstream_ver=${pkgver/beta./-beta.}
pkgdesc='UI enhancements and local usage telemetry for Google Antigravity'
arch=('any')
url='https://github.com/WhiteBr1ck/agy-powertools'
license=('MIT AND Apache-2.0 AND Zlib')
depends=('antigravity>=2.33' 'nodejs>=22.13' 'sh')
optdepends=('libsecret: Secret Service integration for multiple accounts')
provides=("${_pkgname}=${pkgver}")
conflicts=('agy-powertools' 'agy-powertools-git' 'agy-powertools-bin')
install=agy-powertools.install
source=("${_pkgname}-${_upstream_ver}.tar.gz::${url}/archive/refs/tags/v${_upstream_ver}.tar.gz"
        'agy-powertools.sh'
        'LICENSE')
sha256sums=('97919bdc0286bb93706a4592b6bbe205952bb8a930a13a9b09e1601b110ce860'
            '56a8f8511e416a93ed6a08f260c9be3a0332513ca41624151ff460aca1cf0ef5'
            '0db3336be1d50c18d8d0f844a996cdddaf66a018dbdee58ab94933c1c6ffc2e9')

build() {
  cd "${_pkgname}-${_upstream_ver}"
  node scripts/build-release.mjs "${srcdir}/release"
}

package() {
  local _payload="${pkgdir}/usr/share/${_pkgname}"
  local _licenses="${pkgdir}/usr/share/licenses/${pkgname}"

  install -d "$_payload"
  bsdtar -xf "${srcdir}/release/${_pkgname}-v${_upstream_ver}.zip" -C "$_payload" \
    --strip-components 1 --no-same-owner
  install -Dm755 agy-powertools.sh "${pkgdir}/usr/bin/${_pkgname}"

  install -Dm644 -t "$_licenses" "$_payload/LICENSE" "$_payload/lib/vendor/"*.txt
  install -Dm644 LICENSE "${_licenses}/LICENSE-0BSD"
}
