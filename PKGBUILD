# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-normal-nl-vf
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Normal NL monospace font (normal, no ligatures, variable)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-normal-nl')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNormalNL-VF.zip")
b2sums=('c7018e94b4231b836628de419562f6c68873ac4be69f8333ffdd40c6bdee62da38c45caff31c8e7680cd6734abb841d4cfb9a338ab66bf5b591697c570fbdd12')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
