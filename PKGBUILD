# Maintainer: fasterinnerlooper <shafiq.jetha@outlook.com>
pkgname=mdterm
pkgver=1.4.0
pkgrel=1
pkgdesc="Render Markdown files beautifully in the terminal"
arch=('x86_64')
url="https://github.com/fasterinnerlooper/mdterm"
license=('MIT')
depends=('glibc')
source=("https://github.com/fasterinnerlooper/mdterm/releases/download/v1.4.0/mdterm-linux-x64.tar.gz")
sha256sums=('0a1cc871f24d44c8e6c5c081a65839eea057b982a9084b1fb73facf522f28ae3')

package() {
    install -Dm755 "$srcdir/mdterm" "$pkgdir/usr/bin/mdterm"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
}
