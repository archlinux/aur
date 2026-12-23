# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=traefik-forward-auth-bin
pkgver=4.17.1
pkgrel=1
pkgdesc="Forward authentication service with Google and OpenID login for Traefik"
arch=('x86_64' 'aarch64')
url="https://github.com/ItalyPaleAle/traefik-forward-auth"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/traefik-forward-auth-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/traefik-forward-auth-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('9d3c7d330d4b64a1a4865cb10871fdc7a3661e2fcabf591b8e2ee721bd867dea')
sha256sums_aarch64=('54d10a35e41366427667880d01217b9a3e09bccdc0bee06178f6bd5a7045249c')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="traefik-forward-auth-${pkgver}-linux-amd64" ;;
    aarch64) _dir="traefik-forward-auth-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/traefik-forward-auth" "${pkgdir}/usr/bin/traefik-forward-auth"
  install -Dm644 "${_dir}/LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
