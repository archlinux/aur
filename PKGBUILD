# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-nl
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono NL monospace font (round corners, no ligatures, static TTF)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-nl-vf')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNL-TTF.zip")
b2sums=('854d0dfa63dea09238b1cb4db159ac60723a9a8f97401e4caca3c7df0f64124fc00a953882ec29681be4a83b389d0d121f8ed611e1499e87f31f1a00dd13343b')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
