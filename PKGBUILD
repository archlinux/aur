# Maintainer: XIAYM <xiaym123@qq.com>
# Repackages the official x86_64 AppImage from the latest GitHub release.

pkgname=b-launcher-appimage
pkgver=0.8.1
pkgrel=1
pkgdesc='Lightweight Minecraft launcher repackaged from the official AppImage'
arch=('x86_64')
url='https://github.com/bi-software/b-launcher'
license=('MIT')
depends=('glibc')
optdepends=('java-runtime: Java runtime required to launch Minecraft')
provides=('b-launcher')
conflicts=('b-launcher')
options=('!strip' '!debug' '!lto' '!purge')

source=(
    "https://github.com/bi-software/b-launcher/releases/download/${pkgver}/b-launcher-linux-x86_64.AppImage"
    "https://raw.githubusercontent.com/bi-software/b-launcher/${pkgver}/LICENSE"
)
noextract=('b-launcher-linux-x86_64.AppImage')
sha256sums=(
    '15b00f1a126d6ae5666e5b835564fe13bf0a67b9ccf4d86464863174dba8de9c'
    'd100f899a88e0a3ea5b9d4a3c4717f7f451268baf46b9596867a354c407ab56e'
)

prepare() {
    chmod +x b-launcher-linux-x86_64.AppImage
    rm -rf squashfs-root
    ./b-launcher-linux-x86_64.AppImage --appimage-extract >/dev/null
}

package() {
    install -D -m755 squashfs-root/usr/bin/b-launcher \
        "${pkgdir}/usr/bin/b-launcher"
    install -D -m644 squashfs-root/b-launcher.desktop \
        "${pkgdir}/usr/share/applications/b-launcher.desktop"
    install -D -m644 squashfs-root/b-launcher.png \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/b-launcher.png"
    install -D -m644 squashfs-root/usr/share/icons/hicolor/scalable/apps/b-launcher.svg \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/b-launcher.svg"
    install -D -m644 LICENSE \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
