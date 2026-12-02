# Maintainer: fasterinnerlooper <shafiq.jetha@outlook.com>
pkgname=mdterm
pkgver=1.3.7
pkgrel=1
pkgdesc="Render Markdown files beautifully in the terminal"
arch=('x86_64')
url="https://github.com/fasterinnerlooper/mdterm"
license=('MIT')
depends=('glibc')
source=("https://github.com/fasterinnerlooper/mdterm/releases/download/v1.3.7/mdterm-linux-x64.tar.gz")
sha256sums=('df0e3624b666124a862930f1af7fcdd45c383ec904a234126d958abb328ddfc5')

package() {
    install -Dm755 "$srcdir/mdterm" "$pkgdir/usr/bin/mdterm"
}
