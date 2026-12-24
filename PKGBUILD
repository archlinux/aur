# Maintainer: bookshiyi <bookshiyi at users dot noreply dot github dot com>
#
# AUR Nightly 包 cam4u-nightly-bin 的模板，由 .github/packaging/publish/render-pkgbuild.sh
# 在每次 Nightly 发布后渲染：pkgver 来自 nightly Release 的 latest.json，预发布号里的
# `-` 会换成 `.`（PKGBUILD 的 pkgver 不允许连字符）。
#
# source 指向固定滚动 tag `nightly`，资产每天会被覆盖，因此无法固定 sha256sums，
# 这里使用 SKIP。渲染时会把下载到的归档与
# https://github.com/bookshiyi/cam4u/releases/download/nightly/latest.json 里的 digest 对比，
# 但用户之后从 AUR 重建时可能下载到更新后的滚动归档，记录的版本可能与实际二进制
# 不一致；这是滚动 tag + SKIP 的已知取舍。
pkgname=cam4u-nightly-bin
_pkgname=cam4u
pkgver=0.2.8.nightly.20261224.51524432838
pkgrel=1
pkgdesc="Multi-camera USB preview app built with Rust and GPUI (nightly)"
arch=('x86_64')
url="https://github.com/bookshiyi/cam4u"
license=('Apache-2.0')
depends=('libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'libstdc++' 'vulkan-icd-loader')
options=('!strip' '!debug')
provides=("cam4u=$pkgver")
conflicts=('cam4u' 'cam4u-bin')
optdepends=('ffmpeg: 录制视频')
source=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/nightly/cam4u-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('SKIP')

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
