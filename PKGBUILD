# Maintainer: Yousef Alharbi <yo2w86@gmail.com>
pkgname=nmrs-tui-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="A fast Vim-friendly NetworkManager TUI built in Rust (prebuilt binary)."
arch=('x86_64' 'aarch64')
url="https://github.com/y2w8/nmrs-tui"
license=('GPL-3.0-only')
depends=('networkmanager')
provides=('nmrs-tui')
conflict=('nmrs-tui')

source_x86_64=("$pkgname-$pkgver-x86_64::https://github.com/y2w8/nmrs-tui/releases/download/v$pkgver/nmrs-tui-x86_64-linux")
source_aarch64=("$pkgname-$pkgver-aarch64::https://github.com/y2w8/nmrs-tui/releases/download/v$pkgver/nmrs-tui-aarch64-linux")

sha256sums_x86_64=('cf7e4c3ea8df3da3b72178c832f6daf6cf4d80e155a14c1270d7f156e276c5fa')
sha256sums_aarch64=('81db9724c204d088e646e1e2d6eff48239a0d424bad2a0affe4c2f54b59305c3')

package() {
  install -Dm755 "$srcdir/$pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/nmrs-tui"
}
