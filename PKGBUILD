# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=find-gh-poc-bin
_pkgname=find-gh-poc
pkgver=2.0.0
pkgrel=1
pkgdesc="Find proof-of-concept exploits for CVEs on GitHub"
arch=('x86_64' 'aarch64')
url="https://github.com/trickest/find-gh-poc"
license=('MIT')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/trickest/find-gh-poc/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/find-gh-poc-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/find-gh-poc-${pkgver}-linux-arm64.tar.gz")
sha256sums=('aeade40a840a8ac314b7e2d01dfa122ba0ed978c4b399b1b1400471773f44cb4')
sha256sums_x86_64=('65eb5db77440dce1f6d39b2f3efcd9d548a3f32ca0d5e56e535782f0bc864d12')
sha256sums_aarch64=('3fea4943e751d2e2134913dedd3e99d977f08042c4771547d18fe961192c126e')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
  esac
  install -Dm755 "find-gh-poc-${pkgver}-linux-${_arch}" "${pkgdir}/usr/bin/find-gh-poc"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
