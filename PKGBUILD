# shellcheck shell=bash
# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: Chinmay Dalal <TILDE chinmay SLASH public-inbox AT lists.sr.ht>

declare srcdir pkgdir
pkgname=ttf-ioskeley-mono
pkgver=2.2.0
pkgrel=1
pkgdesc=" Iosevka configuration to mimic the look and feel of Berkeley Mono as closely as possible"
arch=(any)
url="https://github.com/ahatem/IoskeleyMono"
license=('OFL-1.1')
options=(!strip)
source=("$pkgname-$pkgver-normal.zip::${url}/releases/download/v${pkgver}/IoskeleyMono.zip"
    "$pkgname-$pkgver-term.zip::${url}/releases/download/v${pkgver}/IoskeleyMono-Term.zip"
    "$pkgname-$pkgver-nl.zip::${url}/releases/download/v${pkgver}/IoskeleyMono-NL.zip"
    "LICENSE::https://raw.githubusercontent.com/ahatem/IoskeleyMono/refs/tags/v${pkgver}/LICENSE")
sha256sums=('ec31760f86286bc0ef6ebb6110fdfebd3cd57e7f5612c49c2870ffa60fa4bafb'
            'd33cc93ff6fbab0d65abb07073caacc739fb3469ab5e62eff45c60ec15479899'
            '1891c98f696f4eabca2486ec6da1aa5576aa936fda5f3ef24b360b49e8e58948'
            '1084285bd2bddf706d566e11a92fcbae2706da4a8eafac49ed34c871d01fb7fe')

package() {
    install -vDm644 -t "$pkgdir/usr/share/fonts/TTF" {SemiCondensed,Normal}/Hinted/*.ttf
    install -vDm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE
}

# vim:set ts=4 sw=4 et:
