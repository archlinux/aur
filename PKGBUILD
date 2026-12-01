# Maintainer: nizne <nizne at outlook dot com>
# SPDX-License-Identifier: 0BSD
pkgname=agy-powertools
pkgver=2.19.4
pkgrel=1
pkgdesc='Interface enhancements and local usage telemetry for Google Antigravity'
arch=('any')
url='https://github.com/WhiteBr1ck/agy-powertools'
license=('MIT' '0BSD')
depends=('antigravity>=2.33' 'nodejs>=22.13' 'sh')
optdepends=('libsecret: Secret Service integration for multiple accounts')
install=agy-powertools.install
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        'agy-powertools.sh'
        'LICENSE')
sha256sums=('e52323b083d041bbd99b9d4a36baaa7b9201b73a59de4420811edd2be9666db1'
            '56a8f8511e416a93ed6a08f260c9be3a0332513ca41624151ff460aca1cf0ef5'
            '0db3336be1d50c18d8d0f844a996cdddaf66a018dbdee58ab94933c1c6ffc2e9')

build() {
  cd "${pkgname}-${pkgver}"
  node scripts/build-release.mjs "${srcdir}/release"
}

package() {
  local _payload="${pkgdir}/usr/share/${pkgname}"
  local _licenses="${pkgdir}/usr/share/licenses/${pkgname}"

  install -d "$_payload"
  bsdtar -xf "${srcdir}/release/${pkgname}-v${pkgver}.zip" -C "$_payload" \
    --strip-components 1 --no-same-owner
  install -Dm755 agy-powertools.sh "${pkgdir}/usr/bin/${pkgname}"

  install -Dm644 -t "$_licenses" "$_payload/LICENSE" "$_payload/lib/vendor/"*.txt
  install -Dm644 LICENSE "${_licenses}/LICENSE-0BSD"
}
