# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-normal-vf
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Normal monospace font (normal, ligatures, variable)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-normal')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMonoNormal-VF.zip")
b2sums=('ef73f91922457bb17097912c055bd2cc16b2e756657b38658c7a413492ad9cf75c7324de5e9e50f68740e8ad4bb66ab9a3c52b4b90551f0f7f8b90fafc34400d')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
