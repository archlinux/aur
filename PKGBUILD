# Contributor: gryffyn <me@gryffyn.io>
# Maintainer: tee < teeaur at duck dot com >

pkgname=archiveweb.page-appimage
pkgver=0.17.3
pkgrel=1
pkgdesc="An Electron based application for interactive, high-fidelity web archiving"
arch=('x86_64')
url="https://github.com/webrecorder/archiveweb.page"
license=('AGPL-3.0-or-later')
depends=('fuse2' 'glibc' 'hicolor-icon-theme' 'zlib')
makedepends=('asar')
options=(!strip)
source=("${url}/releases/download/v${pkgver}/ArchiveWeb.page-${pkgver}.AppImage"
        "ArchiveWeb.page.desktop")
sha256sums=('e553470518af48d98aa2473d0df61ee3acd7d4c9f90fea1268803f80852ef36f'
            'c4719dda47e010dc9ad4dbe191b823acca6e9f74f7d28380215517c109990c2c')

prepare() {
    sed -i "s/{pkgversion}/${pkgver}/" ArchiveWeb.page.desktop

    chmod +x "ArchiveWeb.page-${pkgver}.AppImage"
    "./ArchiveWeb.page-${pkgver}.AppImage" --appimage-extract

    asar ef squashfs-root/resources/app.asar dist/electron/icon.png
}

package() {
    install -Dm755 "ArchiveWeb.page-${pkgver}.AppImage" "${pkgdir}/opt/ArchiveWeb.page/ArchiveWeb.page.AppImage"

    install -dm755 "${pkgdir}/usr/bin"
    ln -s /opt/ArchiveWeb.page/ArchiveWeb.page.AppImage "${pkgdir}/usr/bin/ArchiveWeb.page"

    install -Dm644 "ArchiveWeb.page.desktop" -t "${pkgdir}/usr/share/applications/"
    cp -r --no-preserve=mode,ownership "squashfs-root/usr/share/icons" "${pkgdir}/usr/share/"
    install -Dm644 icon.png "${pkgdir}"/usr/share/icons/hicolor/128x128/apps/ArchiveWeb.page.png
}
