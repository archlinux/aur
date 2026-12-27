# Maintainer: Nastem <pengsteam16@gmail.com>
pkgname=netdiskgo-bin
pkgver=0.24.5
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
sha256sums_x86_64=('a5732c0aeefd1af7f27475f8349114a034d30406028ae76608d5eaf1253f58e2')
sha256sums_aarch64=('64c95cae40833184b3752ef94363c0e1646d01cf733afa91c3b06df3f642e3a9')

package() {
    install -Dm755 netdiskgo "$pkgdir/usr/bin/netdiskgo"
    ln -s netdiskgo "$pkgdir/usr/bin/baidunetgo"
    install -Dm644 netdiskgo.desktop "$pkgdir/usr/share/applications/netdiskgo.desktop"
    install -Dm644 netdiskgo.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/netdiskgo.png"
    install -Dm644 "netdiskgo-$pkgver-NOTICE" "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}
