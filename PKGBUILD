# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-nf-cn
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Nerd Font + CN (round corners, ligatures, static TTF)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-nf-cn-vf')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMono-NF-CN.zip")
b2sums=('21af5f5d04d575fa208664f233fc6bea3fbf94410454d2e5bfa8ec00792993fcbc85313a0dbacbde89d7cdfe84285f21372fcfe9749c542da070d98cdbc40e57')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
