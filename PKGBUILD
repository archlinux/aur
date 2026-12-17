# Maintainer: nizne <nizne at outlook dot com>
# SPDX-License-Identifier: 0BSD
_pkgname=agy-powertools
pkgname=agy-powertools-git
pkgver=2.19.4.r1.g35b1fa3
pkgrel=1
pkgdesc='UI enhancements and local usage telemetry for Google Antigravity'
arch=('any')
url='https://github.com/WhiteBr1ck/agy-powertools'
license=('MIT AND Apache-2.0 AND Zlib')
depends=('antigravity>=2.33' 'nodejs>=22.13' 'sh')
makedepends=('git')
optdepends=('libsecret: Secret Service integration for multiple accounts')
provides=("${_pkgname}=${pkgver}")
conflicts=('agy-powertools' 'agy-powertools-beta' 'agy-powertools-bin')
install=agy-powertools.install
source=("${_pkgname}::git+${url}.git#branch=main"
        'agy-powertools.sh'
        'LICENSE')
sha256sums=('SKIP'
            '56a8f8511e416a93ed6a08f260c9be3a0332513ca41624151ff460aca1cf0ef5'
            '0db3336be1d50c18d8d0f844a996cdddaf66a018dbdee58ab94933c1c6ffc2e9')

pkgver() {
  cd "${_pkgname}" || return

  local _description
  _description=$(git describe --long --tags --match 'v[0-9]*') || return
  sed -E \
    -e 's/^v//' \
    -e 's/^([0-9]+\.[0-9]+\.[0-9]+)-([[:alpha:]])/\1\2/' \
    -e 's/-/./g' \
    -e 's/\.([0-9]+)\.(g[0-9a-f]+)$/.r\1.\2/' <<< "$_description"
}

build() {
  cd "${_pkgname}"
  node scripts/build-release.mjs "${srcdir}/release"
}

package() {
  local _payload="${pkgdir}/usr/share/${_pkgname}"
  local _licenses="${pkgdir}/usr/share/licenses/${pkgname}"
  local _version
  _version=$(node -p 'require(process.argv[1]).version' "${srcdir}/${_pkgname}/package.json")

  install -d "$_payload"
  bsdtar -xf "${srcdir}/release/${_pkgname}-v${_version}.zip" -C "$_payload" \
    --strip-components 1 --no-same-owner
  install -Dm755 agy-powertools.sh "${pkgdir}/usr/bin/${_pkgname}"

  install -Dm644 -t "$_licenses" "$_payload/LICENSE" "$_payload/lib/vendor/"*.txt
  install -Dm644 LICENSE "${_licenses}/LICENSE-0BSD"
}
