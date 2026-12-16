# Maintainer: RK <rk@rkevin.dev>

pkgname=reticulum-meshchatx-bin
pkgver=4.13.0
pkgrel=1
pkgdesc='All-in-one Reticulum client, fork of Reticulum MeshChat'
arch=('x86_64')
url="https://github.com/Quad4-Software/MeshChatX"
license=('0BSD')
source=("${url}/releases/download/v${pkgver}/meshchatx-desktop-x64.deb")
sha256sums=('51330a16bef10e09cb5a47b10015b3f10831ac386189e216529b2414c678411f')

package() {
    tar xf data.tar.xz
    mkdir -p "$pkgdir/opt/" "$pkgdir/usr/bin/"
    cp -ar 'opt/Reticulum MeshChatX/' "$pkgdir/opt/"
    cp -ar 'usr/share/' "$pkgdir/usr/"
    ln -s '/opt/Reticulum MeshChatX/reticulum-meshchatx' "$pkgdir/usr/bin/reticulum-meshchatx"
}
