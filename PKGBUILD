# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-normal
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Normal monospace font (normal, ligatures, static TTF)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-normal-vf')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNormal-TTF.zip")
b2sums=('173b1170854e6ecba2894a63eeb3a5c0d0df787bc634d1d4c674c48d9b1e88adc04f2b7b0897fb67c8f5990834d68185dee934df1f74cc2202a2ef4f2993b4bd')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
