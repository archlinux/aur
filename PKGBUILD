# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-nl-nf-cn-vf
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono NL Nerd Font + CN (round corners, no ligatures, variable)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-nl-nf-cn')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNL-NF-CN-VF.zip")
b2sums=('3877bf0684631d7f676f26906c33d5c99bb3e6207265ca4c1c2588ebb7dad61c0c21db26bad6ec91e84ee350a5600181795900d9705e57376b802d7be540339e')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
