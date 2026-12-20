# Maintainer: Nastem <pengsteam16@gmail.com>
pkgname=netdiskgo-bin
pkgver=0.17.2
pkgrel=1
pkgdesc='Native desktop client for Baidu Netdisk and Quark Drive'
arch=('x86_64' 'aarch64')
url='https://github.com/pengstem/NetdiskGo'
license=('LicenseRef-NetdiskGo')
depends=('glibc' 'hicolor-icon-theme' 'gtk4' 'vulkan-icd-loader' 'libsecret' 'alsa-lib' 'libpulse')
optdepends=('mpv: video and additional audio format playback'
            'org.freedesktop.secrets: store session keys in the desktop keyring')
provides=("netdiskgo=$pkgver" "baidunetgo=$pkgver")
conflicts=('netdiskgo' 'baidunetgo' 'baidunetgo-bin')
options=('!strip' '!debug')
source=("netdiskgo-$pkgver-NOTICE::https://raw.githubusercontent.com/pengstem/NetdiskGo/v$pkgver/NOTICE")
source_x86_64=("$url/releases/download/v$pkgver/netdiskgo-$pkgver-linux-amd64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/netdiskgo-$pkgver-linux-arm64.tar.gz")
sha256sums=('ff78c7fcff06c568ccd6c061eea7a3bea13f03672feb33687857e476e92f065f')
sha256sums_x86_64=('870c178db6d0638869ab64dd94496bbf0c4818c476756b4a4754c47458cee112')
sha256sums_aarch64=('b315943681a930a6fa8cd2acc9c184c94e5574c7856275d3a1e87f1882d57995')

package() {
    install -Dm755 netdiskgo "$pkgdir/usr/bin/netdiskgo"
    ln -s netdiskgo "$pkgdir/usr/bin/baidunetgo"
    install -Dm644 netdiskgo.desktop "$pkgdir/usr/share/applications/netdiskgo.desktop"
    install -Dm644 netdiskgo.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/netdiskgo.png"
    install -Dm644 "netdiskgo-$pkgver-NOTICE" "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}
