# Maintainer: bookshiyi <bookshiyi at users dot noreply dot github dot com>
#
# 正式版 cam4u-bin 的模板，由 .github/packaging/publish/render-pkgbuild.sh 在每次 tag
# 发布后渲染：pkgver 和 sha256sums 会被替换成实际版本和 release 资产校验和。
# 手工更新时改完这两项再跑 updpkgsums 即可。
pkgname=cam4u-bin
_pkgname=cam4u
pkgver=0.2.9
pkgrel=1
pkgdesc="Multi-camera USB preview app built with Rust and GPUI"
arch=('x86_64')
url="https://github.com/bookshiyi/cam4u"
license=('Apache-2.0')
depends=('libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'libstdc++' 'vulkan-icd-loader')
options=('!strip' '!debug')
provides=("cam4u=$pkgver")
conflicts=('cam4u' 'cam4u-nightly-bin')
optdepends=('ffmpeg: 录制视频')
source=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/cam4u-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('d017e8844383a5752534dc846de4b3a91ec30ab7c8b1bb3498676a7b9fac5f0e')

package() {
    install -Dm755 "$srcdir/cam4u" "$pkgdir/usr/bin/cam4u"
    install -Dm644 "$srcdir/share/applications/cam4u.desktop" \
        "$pkgdir/usr/share/applications/cam4u.desktop"
    install -Dm644 "$srcdir/share/icons/hicolor/scalable/apps/cam4u.svg" \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/cam4u.svg"
    install -Dm644 "$srcdir/share/icons/hicolor/256x256/apps/cam4u.png" \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/cam4u.png"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
