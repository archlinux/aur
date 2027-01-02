# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono-nf-vf
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono Nerd Font (round corners, ligatures, variable)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-nf')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMono-NF-VF.zip")
b2sums=('9814889dc96ab479b33e3b9c356b8c9a2a8dd4cbff9d5ad4a756fc5b39b6e80efdf47f6df43e4ce313815b5e6e7d1d97137edd90c6c7448313b20bba7a3dbbc3')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
