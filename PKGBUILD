# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=idp-scim-sync-bin
_pkgname=idp-scim-sync
pkgver=0.46.5
pkgrel=1
pkgdesc="Sync Google Workspace users and groups to AWS IAM Identity Center over SCIM"
arch=('x86_64' 'aarch64')
url="https://github.com/slashdevops/idp-scim-sync"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/slashdevops/idp-scim-sync/v${pkgver}/LICENSE")
source_x86_64=("idpscim-${pkgver}-x86_64.zip::${_dl}/idpscim-linux-amd64.zip"
               "idpscimcli-${pkgver}-x86_64.zip::${_dl}/idpscimcli-linux-amd64.zip")
source_aarch64=("idpscim-${pkgver}-aarch64.zip::${_dl}/idpscim-linux-arm64.zip"
                "idpscimcli-${pkgver}-aarch64.zip::${_dl}/idpscimcli-linux-arm64.zip")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('8f1c57bb2840de32d95593180b3cbe618e525a6fc9f1542d2c956c315356f3e6'
                   '33640748e244beecbd907316367784a26012b086effb475ddba144df69f20462')
sha256sums_aarch64=('29b395b7936f9826c655c6125009bf3ef57c8cc02bd19e3e177f6a1b2ebde3e8'
                    '634919f317fb03d9aebd55f62234b3f03f813f3a6c397f094c12474c083f1707')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
  esac
  install -Dm755 "idpscim-linux-${_arch}" "${pkgdir}/usr/bin/idpscim"
  install -Dm755 "idpscimcli-linux-${_arch}" "${pkgdir}/usr/bin/idpscimcli"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
