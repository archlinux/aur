# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=traefik-forward-auth-bin
pkgver=4.17.0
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
sha256sums_x86_64=('afb8fd1395bdbf8b3cad747e2e3301a79f06a440821b9f715612377b4dcfe2f5')
sha256sums_aarch64=('c56d85599144d7972f6460a3b3b3da1b037007b6795d6cf0c0f191bf5b63008d')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="traefik-forward-auth-${pkgver}-linux-amd64" ;;
    aarch64) _dir="traefik-forward-auth-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/traefik-forward-auth" "${pkgdir}/usr/bin/traefik-forward-auth"
  install -Dm644 "${_dir}/LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
