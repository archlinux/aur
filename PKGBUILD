# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=idp-scim-sync-bin
_pkgname=idp-scim-sync
pkgver=0.46.2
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
sha256sums_x86_64=('9a17ac3a77602464a30afa684d65605a167f1f707a94c412018fd6f8c9f35e3d'
                   '9fb28ad928cbed4b774b12d9b5ec9a11381b0f627c601b84ba28c662bf8a50fb')
sha256sums_aarch64=('9df3f341653bd8e304d0dde2443b085daab4bc175bb2ee8dde4174ab49b807ca'
                    'ab00d71b1cfa4622302fb643218816ae0940bedb6fa211ad9d80bc497a383281')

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
