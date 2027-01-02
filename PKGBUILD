# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-nf-cn-vf
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Nerd Font + CN (round corners, ligatures, variable)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-nf-cn')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMono-NF-CN-VF.zip")
b2sums=('51f89cce1e335fad44976d865efffef7670f909d824efe68716b6da79da1dd9a6b11c40c862086f34482db081d91f68a32e1c56742892e79df2d1a53456844e0')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
