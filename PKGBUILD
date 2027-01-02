# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-normal-nf-cn-vf
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Normal Nerd Font + CN (normal, ligatures, variable)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-normal-nf-cn')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNormal-NF-CN-VF.zip")
b2sums=('a87851cdf0b73ac61e152a37713b4598941366532e77434187320fbd3defc3f4f5ad92e490d2506f7f405a32028b8fb22067ba1306fb2ad6425c70b2f019aec2')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
