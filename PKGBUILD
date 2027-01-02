# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-normal-nf-cn
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Normal Nerd Font + CN (normal, ligatures, static TTF)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-normal-nf-cn-vf')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNormal-NF-CN.zip")
b2sums=('0258664f17a84763b35960b01f778a1d2c71430c6976af66c5be9656a8e4434dba74f2a2bf4f19245f15d788404f9cf015c472a3f2ba47ea4799829fdd96041b')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
