# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=walles
_pkgname=riff
pkgname=${_pkgname}diff-bin
pkgver=3.7.1
pkgrel=1
pkgdesc='A diff filter highlighting which line parts have changed'

url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/${pkgver}"

arch=('x86_64' 'aarch64')
_barch=('x86_64' 'aarch64')

license=('MIT')

conflicts=("${_pkgname}" "${_pkgname}-bin" "${pkgname%%-bin}")
replaces=("${_pkgname}-bin")
provides=("${_pkgname}")

source=("LICENSE-${pkgver}::${_urlraw}/LICENSE"
        "README-${pkgver}.md::${_urlraw}/README.md")
source_x86_64=("${_pkgname}-${arch[0]}-${pkgver}::${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-${_barch[0]}-linux")
source_aarch64=("${_pkgname}-${arch[1]}-${pkgver}::${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-${_barch[1]}-linux")
sha256sums=('8fe11bd57802035aa8be7cb7382edd1e5f7e53cc6d2ca078271b59b1f94bde26'
            '006cbc063998d53d7a80047c79d04d7f8dc65101eb13ec9e453ad784f3b03450')
sha256sums_x86_64=('dc68604cf544b28618b391ab3f81b50b57d84b68da5c9fa77a70aedbb84c88ed')
sha256sums_aarch64=('2438340c5f9ce647c06f5d7f515473cf51e4a626a1339d17a5bb81596fb3eff9')


package() {
  cd "$srcdir/" || exit

  install -Dm755 "${_pkgname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_pkgname}"

  install -Dm644 "README-${pkgver}.md" "$pkgdir/usr/share/doc/$pkgname/README.md"

  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/$pkgname/LICENSE"
}
