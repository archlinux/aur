# Maintainer: Lionel Miller <delonorm at gmail dot com>
# Maintainer: Marat Talipov <t-marat.yandex.ru>
# Maintainer: Andrey Kolchenko <andrey@kolchenko.me>

pkgname=kontur-plugin
pkgver=4.16.0.6195
pkgrel=1
pkgdesc='Kontur.Plugin is an extension for web browsers that allows users to perform cryptographic operations in SKB Kontur services.'
arch=('x86_64')
license=('proprietary')
depends=(
    'gtk3'
    'cryptopro-csp-k1'
    'jacartauc'
)
optdepends=('rutoken-connect')
url='https://help.kontur.ru/plugin/'
source=("${pkgname}-${pkgver}.deb::https://api.kontur.ru/drive/v1/public/diag/files/kontur.plugin.admin.003256.deb")
sha256sums=('f4f39cfdd9178d2daa9eac2e32925c64f6c67e359277758b06a3bd28f980731b')

pkgver() {
    bsdtar -xf control.tar.gz
    grep 'Version:' control | cut -d ' ' -f 2
}

package() {
    bsdtar -xf data.tar.gz -C "${pkgdir}/"
    mv "${pkgdir}/lib/systemd" "${pkgdir}/usr/lib"
    rm -r "${pkgdir}/usr/lib64/"  # /usr/lib64 is a symlink to /usr/lib
    rm -r "${pkgdir}/lib"
}
