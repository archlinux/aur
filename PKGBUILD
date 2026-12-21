# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>

pkgname=emailctl-bin
pkgver=0.1.4
pkgrel=1
pkgdesc='Rust email CLI with Gmail OAuth and generic IMAP/SMTP support'
arch=(x86_64)
url='https://github.com/LIghtJUNction/emailctl'
license=('MIT OR Apache-2.0')
provides=(emailctl)
conflicts=(emailctl)
depends=(openssl)
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/emailctl-$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('86d20ed2e816ca371996767424fda41b73c924f21d70e97b785d029b93c8c1d1')

package() {
    cd "emailctl-$pkgver-$CARCH-unknown-linux-gnu"
    install -Dm755 email -t "$pkgdir/usr/bin/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}

