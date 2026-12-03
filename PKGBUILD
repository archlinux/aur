# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=huginn-proxy-bin
_pkgname=huginn-proxy
pkgver=0.2.0
pkgrel=1
pkgdesc="Reverse proxy that forwards TLS (JA4) and HTTP/2 client fingerprints to backends"
arch=('x86_64' 'aarch64')
url="https://github.com/biandratti/huginn-proxy"
license=('MIT OR Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/${pkgver}"
_raw="https://raw.githubusercontent.com/biandratti/huginn-proxy/${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE-MIT::${_raw}/LICENSE-MIT"
        "${_pkgname}-${pkgver}-LICENSE-APACHE::${_raw}/LICENSE-APACHE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/huginn-proxy-${pkgver}-x86_64-unknown-linux-musl")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/huginn-proxy-${pkgver}-aarch64-unknown-linux-musl")
sha256sums=('ac5022d69486e5596d2739734ac93e8cff808018d56ef76e51726be9f868d035'
            'c64e17156c73151e04dd3490f2a94cc5ef59ca256a54e63a9235dd03394aa844')
sha256sums_x86_64=('95cf4d05df3a75fd6942cf4e1add7b4efbbf0c1ed23ce2a9b2fbb6bc7225091b')
sha256sums_aarch64=('93312d3ac875d6cf11b7542a11c7fc95e031e6c1ad94e9902b7a78a709d82157')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
