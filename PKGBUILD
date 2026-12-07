# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=idp-scim-sync-bin
_pkgname=idp-scim-sync
pkgver=0.46.1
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
sha256sums_x86_64=('ddcf094a26e135eefa487b6d98e70452ecdd51f5ec60d5c9e8970ebc4da5068c'
                   'a5a8db0580e22aefcb7473430a95a4364326daf9786bd72ba9b0be3b54272964')
sha256sums_aarch64=('82021229814525f82d72538a479479782b89011e9382c1bbc60ffcbde01a585e'
                    'bb2bfea5ff42820ac5c762eabe6d27527cccf6fc18f85c8794e15a378ab7c4a3')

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
