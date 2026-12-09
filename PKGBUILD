# Maintainer: Aria Vesta <dev@ariavesta.com>
# Contributor: Jonathan "nekonyuu" Raffre <nk@nyuu.eu>
pkgname=inkdrop
_pkgname=inkdrop
_appid=app.inkdrop.Inkdrop
pkgver=6.3.0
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
sha512sums_x86_64=('cfc601f526da878dc0054f6b8babf8a3b53bbd25025925795b73a5889fbfd1d4815f627978e41ff3b26c966993d7e945b0374eb46f0311b34a18d217b6477187')
sha512sums_aarch64=('d79193775eb1c167a2dadf28f4b1fa5d3840909862cf85fab5726f6906c7a41026c950bdbb38e9770752816fc9661e39405c0c5aa6d99ae069d8dbd9a41ca85d')

package() {
    install -Dm644 ${srcdir}/${_appid}.desktop ${pkgdir}/usr/share/applications/${_appid}.desktop
    install -Dm644 ${srcdir}/${_appid}.metainfo.xml ${pkgdir}/usr/share/metainfo/${_appid}.metainfo.xml
    install -Dm644 ${srcdir}/${_appid}.png ${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_appid}.png

    rm ${srcdir}/${_pkgname}-${pkgver}-${CARCH}.zip ${srcdir}/${_appid}.*

    mkdir -p ${pkgdir}/usr/lib/inkdrop ${pkgdir}/usr/bin
    cp -ar ${srcdir}/* ${pkgdir}/usr/lib/inkdrop
    ln -sf /usr/lib/inkdrop/inkdrop ${pkgdir}/usr/bin/inkdrop
}
