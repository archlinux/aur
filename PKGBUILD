# Maintainer: Aria Vesta <dev@ariavesta.com>
# Contributor: Jonathan "nekonyuu" Raffre <nk@nyuu.eu>
pkgname=inkdrop
_pkgname=inkdrop
_appid=app.inkdrop.Inkdrop
pkgver=6.3.1
pkgrel=1
pkgdesc="The Note-taking App with Robust Markdown Editor"
arch=('x86_64' 'aarch64')
url="https://www.inkdrop.app/"
license=('custom')
depends=('gnome-keyring' 'gtk3' 'libsecret' 'libxss' 'nss')
optdepends=('python' 'nodejs')
options=(!debug !strip)

source_x86_64=(${_pkgname}-${pkgver}-x86_64.zip::https://dist.inkdrop.app/releases/inkdrop-${pkgver}-x64-linux.zip)
source_aarch64=(${_pkgname}-${pkgver}-aarch64.zip::https://dist.inkdrop.app/releases/inkdrop-${pkgver}-arm64-linux.zip)
sha512sums_x86_64=('6153363d7225f996963bc8c9922326ddfda158f85c34fc3859351440b13f7e7b507383277aff49fe8df2fb580d10693777c9bdcff26937eeea3e0cfd3b776b35')
sha512sums_aarch64=('46901022f789802c2dbd500762c3745e9cd3239deaf6c31a2a6d833ccd896aab3f9a052fc89a9e4a014e95d2af705605e83b36fd4d1976b7c8b1e383f9cc2bd3')

package() {
    install -Dm644 ${srcdir}/${_appid}.desktop ${pkgdir}/usr/share/applications/${_appid}.desktop
    install -Dm644 ${srcdir}/${_appid}.metainfo.xml ${pkgdir}/usr/share/metainfo/${_appid}.metainfo.xml
    install -Dm644 ${srcdir}/${_appid}.png ${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_appid}.png

    rm ${srcdir}/${_pkgname}-${pkgver}-${CARCH}.zip ${srcdir}/${_appid}.*

    mkdir -p ${pkgdir}/usr/lib/inkdrop ${pkgdir}/usr/bin
    cp -ar ${srcdir}/* ${pkgdir}/usr/lib/inkdrop
    ln -sf /usr/lib/inkdrop/inkdrop ${pkgdir}/usr/bin/inkdrop
}
