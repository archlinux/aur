# Maintainer: RagnarokReinier <contact at limbatus dot com>
pkgname=toa-player-bin
pkgver=0.1.2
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
sha256sums_x86_64=('b1b5e31e2638c5f64e021d59405f83886b8f8da1dd9faf5716b2361f7d9136c5')
sha256sums_aarch64=('5092400fd8c75ba429aeb975d07ad411efc590740611eac076626d8ff6320a9b')

package() {
    bsdtar -xf data.tar.* ./usr
    install -Dm755 usr/bin/toa "$pkgdir/usr/bin/toa"
    install -Dm644 usr/share/applications/toa.desktop -t "$pkgdir/usr/share/applications"
    install -Dm644 usr/share/icons/hicolor/scalable/apps/toa.svg \
        -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
    install -Dm644 usr/share/doc/toa/{LICENSE,THIRD-PARTY-NOTICES} \
        -t "$pkgdir/usr/share/licenses/$pkgname"
}
