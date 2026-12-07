# Maintainer: Bun Bun <bun.bun@tuta.io>

pkgname=absentmotion-bin
pkgver=5.5.4
pkgrel=1
pkgdesc='The free and Open-source Alight Motion and Capcut Alternative!'
arch=('x86_64')
url='https://github.com/Comett1225/AbsentMotion'
license=('Apache-2.0')
provides=('absentmotion')
conflicts=('absentmotion')
depends=(
    'alsa-lib'
    'fontconfig'
    'freetype2'
    'glibc'
    'libglvnd'
    'libx11'
    'libxext'
    'libxi'
    'libxrender'
    'libxtst'
    'zlib'
)
options=('!strip')
optdepends=(
    'vulkan-icd-loader: hardware-accelerated previews and exports'
    'libva: hardware video decoding and encoding'
    'xdg-desktop-portal: native file open and save dialogs'
    'xwayland: support for Wayland sessions'
)
source=("${pkgname}-${pkgver}.deb::${url}/releases/download/v${pkgver}/AbsentMotion-${pkgver}-linux-x86_64.deb")
sha256sums=('6eccc014f3ab62c3b7aaf733ca18e79b7ac1621e37105cfce9c2cc06408e249c')

package() {
    bsdtar -xf data.tar.xz -C "$pkgdir/"
    chmod -R go-w "$pkgdir/"

    # binaries
    install -dm755 "$pkgdir/usr/bin"
    ln -s /opt/absentmotion/bin/absentmotion.sh "$pkgdir/usr/bin/absentmotion"

    # desktop entry, icon & mime association
    install -Dm644 "$pkgdir/opt/absentmotion/lib/absentmotion-AbsentMotion.desktop" \
        "$pkgdir/usr/share/applications/absentmotion.desktop"
    install -Dm644 "$pkgdir/opt/absentmotion/lib/AbsentMotion.png" \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/absentmotion.png"
    install -Dm644 "$pkgdir/opt/absentmotion/lib/absentmotion-AbsentMotion-MimeInfo.xml" \
        "$pkgdir/usr/share/mime/packages/absentmotion.xml"
}
