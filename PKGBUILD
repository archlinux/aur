# Maintainer: Nastem <pengsteam16@gmail.com>
pkgname=netdiskgo-bin
pkgver=0.24.6
pkgrel=1
pkgdesc='Native desktop client for Baidu Netdisk and Quark Drive'
arch=('x86_64' 'aarch64')
url='https://pengstem.github.io/NetdiskGo/'
_repo='https://github.com/pengstem/NetdiskGo'
license=('Apache-2.0')
depends=('glibc' 'hicolor-icon-theme' 'gtk4' 'vulkan-icd-loader' 'libsecret' 'alsa-lib' 'libpulse')
optdepends=('mpv: video and additional audio format playback'
            'org.freedesktop.secrets: store session keys in the desktop keyring')
provides=("netdiskgo=$pkgver" "baidunetgo=$pkgver")
conflicts=('netdiskgo' 'baidunetgo' 'baidunetgo-bin')
options=('!strip' '!debug')
source=("netdiskgo-$pkgver-NOTICE::https://raw.githubusercontent.com/pengstem/NetdiskGo/v$pkgver/NOTICE")
source_x86_64=("$_repo/releases/download/v$pkgver/netdiskgo-$pkgver-linux-amd64.tar.gz")
source_aarch64=("$_repo/releases/download/v$pkgver/netdiskgo-$pkgver-linux-arm64.tar.gz")
sha256sums=('85a2b016b4910e9d0aa82f760d850ce817e638e501b796482b9b96cde6b3c929')
sha256sums_x86_64=('fd304c4775e1193c83b708767c7f3de3a50d276575f1ce2b47e84e85bf138d52')
sha256sums_aarch64=('b39eb4d0fecd1086a10f4061de7e7c2503cd66f1d15eac03951da6335e60bfd2')

package() {
    install -Dm755 netdiskgo "$pkgdir/usr/bin/netdiskgo"
    ln -s netdiskgo "$pkgdir/usr/bin/baidunetgo"
    install -Dm644 netdiskgo.desktop "$pkgdir/usr/share/applications/netdiskgo.desktop"
    install -Dm644 netdiskgo.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/netdiskgo.png"
    install -Dm644 "netdiskgo-$pkgver-NOTICE" "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}
