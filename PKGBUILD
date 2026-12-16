# Maintainer: RK <rk@rkevin.dev>

pkgname=reticulum-meshchatx-bin
pkgver=4.13.0
pkgrel=3
pkgdesc='All-in-one Reticulum client, fork of Reticulum MeshChat'
arch=('x86_64')
options=('!strip' '!debug') # to preserve appimage
provides=("reticulum-meshchatx=${pkgver}")
conflicts=("reticulum-meshchatx")
url="https://github.com/Quad4-Software/MeshChatX"
license=('0BSD')
source=("${url}/releases/download/v${pkgver}/ReticulumMeshChatX-v${pkgver}-linux-x64.AppImage")
sha256sums=('84b4f279c90471a415924941b7c3d81357253af04d123b357122cee77782f34b')

package() {
    chmod +x "ReticulumMeshChatX-v${pkgver}-linux-x64.AppImage"
    for i in usr/share/icons/hicolor/512x512/apps/com.meshchatx.app.png usr/share/metainfo/com.meshchatx.app.metainfo.xml; do
        "./ReticulumMeshChatX-v${pkgver}-linux-x64.AppImage" --appimage-extract $i
        install -Dm644 "squashfs-root/$i" "$pkgdir/$i"
    done
    "./ReticulumMeshChatX-v${pkgver}-linux-x64.AppImage" --appimage-extract meshchatx-desktop.desktop
    install -Dm644 "squashfs-root/meshchatx-desktop.desktop" "$pkgdir/usr/share/applications/meshchatx-desktop.desktop"
    install -Dm755 "ReticulumMeshChatX-v${pkgver}-linux-x64.AppImage" "$pkgdir/usr/bin/meshchatx-desktop"
}
