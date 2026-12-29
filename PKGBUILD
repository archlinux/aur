# Maintainer: RagnarokReinier <contact at limbatus dot com>
pkgname=toa-player-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Desktop player for local music and podcasts'
arch=('x86_64' 'aarch64')
url='https://github.com/LimbatusDev/toa-player'
license=('GPL-3.0-only')
# Winit loads the X11 and Wayland libraries at runtime.
depends=('alsa-lib' 'fontconfig' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libx11'
         'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'libxrandr' 'wayland')
optdepends=('xdg-desktop-portal: file and folder selection'
            'org.freedesktop.secrets: store credentials for connected services')
provides=("toa-player=$pkgver")
# The unrelated toa package also installs /usr/bin/toa and toa.desktop.
conflicts=('toa' 'toa-player')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/toa_${pkgver}_amd64.deb")
source_aarch64=("$url/releases/download/v$pkgver/toa_${pkgver}_arm64.deb")
sha256sums_x86_64=('bf613d2f6b8108ca4efff3fa598389f7eef954c21060386e662594591012aade')
sha256sums_aarch64=('e87761f85cc01e84022a7df0296fc93158eb31e439377b3808c4a019bfe6be5e')

package() {
    bsdtar -xf data.tar.* ./usr
    install -Dm755 usr/bin/toa "$pkgdir/usr/bin/toa"
    install -Dm644 usr/share/applications/toa.desktop -t "$pkgdir/usr/share/applications"
    install -Dm644 usr/share/icons/hicolor/scalable/apps/toa.svg \
        -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
    install -Dm644 usr/share/doc/toa/{LICENSE,THIRD-PARTY-NOTICES} \
        -t "$pkgdir/usr/share/licenses/$pkgname"
}
