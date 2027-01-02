# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-normal-nl-nf-cn-vf
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Normal NL Nerd Font + CN (normal, no ligatures, variable)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-normal-nl-nf-cn')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNormalNL-NF-CN-VF.zip")
b2sums=('363cfa1856bfbd6d7fb2a12d4137d62a3f688d574ba0e4d7a4d925c46eef659fa0d11fe6883f0f1b33ddf513c8f436e643b312f04792f171f051a5f451cf46af')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
