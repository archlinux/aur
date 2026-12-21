# Maintainer: Nastem <pengsteam16@gmail.com>
pkgname=netdiskgo-bin
pkgver=0.18.0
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
sha256sums=('ff78c7fcff06c568ccd6c061eea7a3bea13f03672feb33687857e476e92f065f')
sha256sums_x86_64=('6a296805a8563953b1e719c968559fc4ad0ba8967ae623fc8c54b75a5193c76e')
sha256sums_aarch64=('d3c5d495aef53079102e2b7322c95c865d8ba2d7cb4c46becf05c2baea581044')

package() {
    install -Dm755 netdiskgo "$pkgdir/usr/bin/netdiskgo"
    ln -s netdiskgo "$pkgdir/usr/bin/baidunetgo"
    install -Dm644 netdiskgo.desktop "$pkgdir/usr/share/applications/netdiskgo.desktop"
    install -Dm644 netdiskgo.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/netdiskgo.png"
    install -Dm644 "netdiskgo-$pkgver-NOTICE" "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}
