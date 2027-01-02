# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-nl-nf-cn
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono NL Nerd Font + CN (round corners, no ligatures, static TTF)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-nl-nf-cn-vf')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNL-NF-CN.zip")
b2sums=('7f0cfeaf611c3bfc0509d3d60b1ed3fba8edba013594df5ea5e6b58935da2053a4aa79233f2f1d36c2e8dc6e8b21b9850c6c019d31b8ecd7a27185c6d4e8e2c6')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
