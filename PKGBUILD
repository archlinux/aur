# Maintainer: Logan <3030994569@qq.com>

pkgname=ttf-maplemono
pkgver=8.1
pkgrel=1
pkgdesc='Maple Mono monospace font (round corners, ligatures, static TTF)'
arch=('any')
url='https://github.com/subframe7536/maple-font'
license=('OFL-1.1')
conflicts=('ttf-maplemono-vf')
options=('!strip' '!debug')
noextract=("${pkgname}-${pkgver}-${pkgrel}.zip")
source=("${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/subframe7536/maple-font/releases/download/v8.1/MapleMono-TTF.zip")
b2sums=('85716b1107556c6e8682c0ef1e01ae09ed2a838eba2a08e6e31e970a2ef8e5af7f0d15d1756772b3f5aaec70c256e5f6b35e75395e6e8979a83a303e85bb854d')

prepare() {
    rm -rf "${srcdir}/extracted"
    mkdir -p "${srcdir}/extracted"
    bsdtar --no-same-owner -xf "${srcdir}/${pkgname}-${pkgver}-${pkgrel}.zip" -C "${srcdir}/extracted"
}

package() {
    install -Dm644 "${srcdir}/extracted/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF/${pkgname}/"
    install -Dm644 "${srcdir}/extracted/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
