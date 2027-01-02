# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-normal-nl-nf-vf
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Normal NL Nerd Font (normal, no ligatures, variable)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-normal-nl-nf')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNormalNL-NF-VF.zip")
b2sums=('30e34a0bfcc3ff88f049ff099453d5d7a977f74b43bb19e30ff237f74966c735a360b90eef66be88337a9f5d1dda024e9a54b9a6328d7337b58c268a4fae7a32')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
