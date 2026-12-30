pkgname=aurestia-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Customizable music player for local, OpenSubsonic and Jellyfin libraries'
arch=('x86_64')
url='https://github.com/E31n/Aurestia'
license=('GPL-3.0-only')
depends=('alsa-lib' 'glibc' 'gcc-libs' 'libxcb' 'libxkbcommon-x11' 'vulkan-icd-loader' 'fontconfig' 'wayland')
optdepends=('vulkan-driver: GPU acceleration' 'org.freedesktop.secrets: store server credentials')
provides=("aurestia=$pkgver")
conflicts=('aurestia')
options=('!strip')
source=("$url/releases/download/v$pkgver/aurestia-$pkgver-linux-x86_64.tar.gz" 'aurestia.desktop')
sha256sums=('55c0bb8d61316dadb74e12bbc61a98327bf7d299f1cca6f3f660416298a64890' 'b95250bfea923d6f2b40f39f404a6cef7804004b4ff43ce06af37c42d4f02eeb')

package() {
    install -Dm755 aurestia/aurestia-desktop "$pkgdir/usr/bin/aurestia"
    install -Dm755 aurestia/aurestia-relay "$pkgdir/usr/bin/aurestia-relay"
    install -Dm644 aurestia.desktop "$pkgdir/usr/share/applications/aurestia.desktop"
    install -Dm644 aurestia/aurestia.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/aurestia.svg"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" aurestia/{LICENSE,NOTICE.md}
    cp -r aurestia/notices "$pkgdir/usr/share/licenses/$pkgname/"
}
