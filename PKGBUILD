# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-nl-nf-vf
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono NL Nerd Font (round corners, no ligatures, variable)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-nl-nf')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNL-NF-VF.zip")
b2sums=('d1a7ebbd2b2436098ebde89efef2d452c533b09ce331867e7ed841e15363a5ccc4cb0b9b489376c6326c4cc3814f231d643f3f1f8b308ee5cab5d536ac6ac52f')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
