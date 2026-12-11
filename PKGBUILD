# Maintainer: Dan Milne <d@nmilne.com>

pkgname=tuber-rs-bin
_pkgname=tuber-rs
pkgver=0.26.0
pkgrel=1
pkgdesc="CLI and TUI to view and manage Tuber and Beanstalkd queues (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/tuberq/tuber-rs"
license=('MIT')
provides=("tuber-cli=$pkgver" "tuber-tui=$pkgver")
conflicts=('tuber-cli' 'tuber-tui')
options=('!strip' '!debug')

source=("$_pkgname-$pkgver-LICENSE::$url/raw/v$pkgver/LICENSE")
source_x86_64=("tuber-cli-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/tuber-cli-x86_64-unknown-linux-musl.tar.gz"
               "tuber-tui-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/tuber-tui-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("tuber-cli-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/tuber-cli-aarch64-unknown-linux-musl.tar.gz"
                "tuber-tui-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/tuber-tui-aarch64-unknown-linux-musl.tar.gz")

sha256sums=('1e32d315d17aad1b936e3b2cf8d25edea713b23ae99b70c2c4f35f01770648a7')
sha256sums_x86_64=('ff0701dd84ca0a288f813aa209d9cd98e73a605265ec185d69d1f5087e09d6c2'
                   '71636bb729c6165807a5072fda2faa923d649cb2099082608ff4b114e4d94b48')
sha256sums_aarch64=('b957c6681d7ed190f1b182079ba6c33fe5540e83818e5dadb1f4ebfb2927bc9a'
                    '83cd7cd4b8a8a5622012a650be86c1c6e09c222ec230ea4d87d1f14f15a7f294')

package() {
	install -Dm755 "$srcdir/tuber-cli" "$pkgdir/usr/bin/tuber-cli"
	install -Dm755 "$srcdir/tuber-tui" "$pkgdir/usr/bin/tuber-tui"
	install -Dm644 "$srcdir/$_pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
