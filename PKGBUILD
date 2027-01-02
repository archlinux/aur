# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-nl-vf
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono NL monospace font (round corners, no ligatures, variable)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-nl')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNL-VF.zip")
b2sums=('cb15a341483275a75da70ab5dc49cf4ad93886917a294c9cabb4974f3a93b82fc4f4b8ffad46cedd66ae618a8a45c330cc1450bdf27032000b9442650d40328d')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
