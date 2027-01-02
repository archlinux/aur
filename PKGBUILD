# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-vf
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono monospace font (round corners, ligatures, variable)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMono-VF.zip")
b2sums=('6f27eb6daad90ace3eff65e8565c50e918dc93ff2fbad242fd37ab0e130f43b182271f85785c67b0d239a1170379a08d0b38dea1a7d3d00251d8ff9566203b52')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
