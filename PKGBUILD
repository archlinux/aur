# Maintainer: Aria Vesta <dev@ariavesta.com>
# Contributor: Jonathan "nekonyuu" Raffre <nk@nyuu.eu>
pkgname=inkdrop
_pkgname=inkdrop
_appid=app.inkdrop.Inkdrop
pkgver=6.2.0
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
sha512sums_x86_64=('d76dbacdb3803191e89bec0945781fec09ce5e8cb45e77d8f7d48c149c7bc51dc97c9a9e7513993e31d1928f3eb6df2e522fd56ecd6bc38385bea9cb57081ff6')
sha512sums_aarch64=('8e2435c850ff701916a2b6c4909efc6a5868bc8c2ed26e63afc4bd8ba28a214f50f31d7d1a029b3a036979ce3dfea3b9e0eefb06eed235bba3e6dcb8c783fa20')

package() {
    install -Dm644 ${srcdir}/${_appid}.desktop ${pkgdir}/usr/share/applications/${_appid}.desktop
    install -Dm644 ${srcdir}/${_appid}.metainfo.xml ${pkgdir}/usr/share/metainfo/${_appid}.metainfo.xml
    install -Dm644 ${srcdir}/${_appid}.png ${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_appid}.png

    rm ${srcdir}/${_pkgname}-${pkgver}-${CARCH}.zip ${srcdir}/${_appid}.*

    mkdir -p ${pkgdir}/usr/lib/inkdrop ${pkgdir}/usr/bin
    cp -ar ${srcdir}/* ${pkgdir}/usr/lib/inkdrop
    ln -sf /usr/lib/inkdrop/inkdrop ${pkgdir}/usr/bin/inkdrop
}
