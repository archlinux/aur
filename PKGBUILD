# Maintainer: Nastem <pengsteam16@gmail.com>
pkgname=netdiskgo-bin
pkgver=0.20.1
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
sha256sums_x86_64=('19f09eda44c3908885f026079b7b6e6cfd7422cb0476847c15d5392c51d562f4')
sha256sums_aarch64=('a21db7459a351af6572596f7c85ef65dd94a905f6f5df6552681c5247cf157a6')

package() {
    install -Dm755 netdiskgo "$pkgdir/usr/bin/netdiskgo"
    ln -s netdiskgo "$pkgdir/usr/bin/baidunetgo"
    install -Dm644 netdiskgo.desktop "$pkgdir/usr/share/applications/netdiskgo.desktop"
    install -Dm644 netdiskgo.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/netdiskgo.png"
    install -Dm644 "netdiskgo-$pkgver-NOTICE" "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}
