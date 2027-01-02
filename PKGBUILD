# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-normal-nf-vf
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Normal Nerd Font (normal, ligatures, variable)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-normal-nf')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNormal-NF-VF.zip")
b2sums=('c20e65caae9ea22011ce308b6f3876355c6cf64bb18f13064f9514a5dfcf1aa57dfe4d0e7a6b85968250f56f26862faa2a69e9d4b1e9892b3f278a30e67a69af')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
