# Maintainer: Nastem <pengsteam16@gmail.com>
pkgname=baidunetgo-bin
pkgver=0.12.2
pkgrel=1
pkgdesc='Native desktop client for Baidu Netdisk with parallel transfers and file previews'
arch=('x86_64' 'aarch64')
url='https://github.com/pengstem/baidunetgo'
license=('LicenseRef-BaiduNetGo')
depends=('glibc' 'hicolor-icon-theme' 'gtk4' 'vulkan-icd-loader' 'libsecret' 'alsa-lib' 'libpulse')
optdepends=('mpv: video and additional audio format playback'
            'org.freedesktop.secrets: store session keys in the desktop keyring')
provides=("baidunetgo=$pkgver")
conflicts=('baidunetgo')
options=('!strip' '!debug')
source=("baidunetgo-$pkgver-NOTICE::https://raw.githubusercontent.com/pengstem/baidunetgo/v$pkgver/NOTICE")
source_x86_64=("$url/releases/download/v$pkgver/baidunetgo-$pkgver-linux-amd64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/baidunetgo-$pkgver-linux-arm64.tar.gz")
sha256sums=('a3afc9fe8787ab6bd5136578205da9bc925aac6641e5e9cf917579e528d905af')
sha256sums_x86_64=('ec50920cea18e87e1836dee4236334e7f549310e544324cbeab8b46eb7acdbb6')
sha256sums_aarch64=('b1ab9a990b4f8507d78cfbabc958ba3901aafaca5b8724cf74435f35194e7915')

package() {
    install -Dm755 baidunetgo "$pkgdir/usr/bin/baidunetgo"
    install -Dm644 baidunetgo.desktop "$pkgdir/usr/share/applications/baidunetgo.desktop"
    install -Dm644 baidunetgo.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/baidunetgo.png"
    install -Dm644 "baidunetgo-$pkgver-NOTICE" "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}
