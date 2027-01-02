# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-normal-nl-nf-cn
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Normal NL Nerd Font + CN (normal, no ligatures, static TTF)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-normal-nl-nf-cn-vf')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNormalNL-NF-CN.zip")
b2sums=('a4669a9fc53d9e9a339c32e65ac15a6c26b04b95c1b7a6866e3a5f9bf0f0251e5f515d99b14f092f8a09b7c44b0af3dad69b011bc94c982b479ccaa2319cf263')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
