# Maintainer: 0x2501 <0x2501@sol740.net>
pkgname=tvmv-bin
pkgver=0.7.1
pkgrel=1
pkgdesc='Command-line tool to bulk-rename TV episode files with minimal fuss.'
arch=('x86_64')
url='https://github.com/keithfancher/tvmv'
license=('GPL-3.0-or-later')
source_x86_64=("https://github.com/keithfancher/tvmv/releases/download/$pkgver/tvmv-$pkgver-linux64.tar.gz")
b2sums_x86_64=('61beb6eb17bd7b966b2c3d17b4a0566d7246dc7293e787e78c7484c42f89d857f4e4fd1dcdd2ed1ec44574e5ce4cc97b73be8188b1a115dcfc52dcc5802dbb26')

package() {
    cd "$srcdir/tvmv-$pkgver/"
    install -Dm755 tvmv "$pkgdir"/usr/local/bin/tvmv
}
