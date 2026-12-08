# Maintainer: Dan Milne <d@nmilne.com>

pkgname=tuber-rs-bin
_pkgname=tuber-rs
pkgver=0.23.0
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
sha256sums_x86_64=('9dbf3dc310947bb538675fd9cfbe6ae3917429d77cf02893b9b513d7e43fdf46'
                   '49d76c2356992314e2dae204de542a55349d75ff05f552db493e448a36323169')
sha256sums_aarch64=('7a0f8313f1c937cc66f956be4fcabbaa340d1efb9aa671607ee960cb02021bfb'
                    '89ce9d9139554e30fb04b3af8419e91cc5fabb4eecb1af5ff21408079fe1bd93')

package() {
	install -Dm755 "$srcdir/tuber-cli" "$pkgdir/usr/bin/tuber-cli"
	install -Dm755 "$srcdir/tuber-tui" "$pkgdir/usr/bin/tuber-tui"
	install -Dm644 "$srcdir/$_pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
