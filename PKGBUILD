# Maintainer: Simon Curtis <simon@jitzu.dev>
pkgname=jz-bin
pkgver=0.1.56
_releasever=0.1.56
pkgrel=1
pkgdesc="The Jitzu programming language interpreter and shell"
arch=('x86_64')
url="https://github.com/jitzulang/jitzu"
license=('MIT')
provides=('jz')
conflicts=('jz')
depends=('glibc')
options=('!strip')
source=("https://github.com/jitzulang/jitzu/releases/download/v${_releasever}/jitzu-${_releasever}-linux-x64.zip"
        "LICENSE::https://raw.githubusercontent.com/jitzulang/jitzu/v${_releasever}/LICENSE")
sha256sums=('de5f218c8f9df65041a112cd9ec4a9ec2fcca47ba3d2e2d8d77cc8f853eabfd0'
            'eb417ae2fb3f0ee56c65eb338b940c2fdaf96aabbcd16ff9cb123db84287ca87')

package() {
    install -Dm755 jz "${pkgdir}/usr/bin/jz"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
