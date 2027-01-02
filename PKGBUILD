# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-normal-nl
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Normal NL monospace font (normal, no ligatures, static TTF)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-normal-nl-vf')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNormalNL-TTF.zip")
b2sums=('4dc52e374466c9317ab193334020b0f186c035de03af1db7434b593706ca7000ea154f7b62eee7d3f1f6f12731acc8925e284f14478a08d9329fca098df2c13b')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
