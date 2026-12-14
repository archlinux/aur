# Maintainer: William Varmus <0 at willvar dot tw>

pkgname=app-store-connect-cli-bin
pkgver=7.18.2
pkgrel=1
pkgdesc='Unofficial command-line client for App Store Connect'
arch=('x86_64')
url='https://github.com/rorkai/App-Store-Connect-CLI'
license=('MIT')
depends=('ca-certificates')
provides=("asc-bin=${pkgver}")
conflicts=('asc' 'asc-bin' 'asc-git' 'app-store-connect-cli')
replaces=('asc-bin')
options=('!strip' '!debug')
_commit='27526ecea0e1882c31227ae83215619a6bfdf914'
_binary="${pkgname}-${pkgver}-linux-amd64"
source=(
  "${_binary}::${url}/releases/download/${pkgver}/asc_${pkgver}_linux_amd64"
  "${pkgname}-LICENSE::https://raw.githubusercontent.com/rorkai/App-Store-Connect-CLI/${_commit}/LICENSE"
)
noextract=("${_binary}")
sha256sums=('999d16c5e368358175f8e7d7fb6ce5c7e997183f1991a70432e905861be6ea77'
            '56fde5f70d5af10b746863208dee6bf0b99e49066da1f76e1800c760e276139b')

package() {
  install -Dm755 "${srcdir}/${_binary}" "${pkgdir}/usr/bin/asc"
  install -Dm644 "${srcdir}/${pkgname}-LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
