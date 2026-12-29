# Maintainer: RagnarokReinier <contact at limbatus dot com>
pkgname=toa-player-bin
pkgver=0.1.0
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
sha256sums_x86_64=('c9ad3f24c9fa2d1884460446741adda1ace7e588b303da526d532532771660f4')
sha256sums_aarch64=('79abdce1d9ec73d23ab9d49813f4510f14d84066d27a6ab89d98eae37a47a41c')

package() {
    bsdtar -xf data.tar.* ./usr
    install -Dm755 usr/bin/toa "$pkgdir/usr/bin/toa"
    install -Dm644 usr/share/applications/toa.desktop -t "$pkgdir/usr/share/applications"
    install -Dm644 usr/share/icons/hicolor/scalable/apps/toa.svg \
        -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
    install -Dm644 usr/share/doc/toa/{LICENSE,THIRD-PARTY-NOTICES} \
        -t "$pkgdir/usr/share/licenses/$pkgname"
}
