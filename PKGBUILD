# Maintainer: 0x2501 <0x2501@sol740.net>
pkgname=tvmv-bin
pkgver=0.7.0
pkgrel=1
pkgdesc='Command-line tool to bulk-rename TV episode files with minimal fuss.'
arch=('x86_64')
url='https://github.com/keithfancher/tvmv'
license=('GPL-3.0-or-later')
source_x86_64=("https://github.com/keithfancher/tvmv/releases/download/$pkgver/tvmv-$pkgver-linux64.tar.gz")
b2sums_x86_64=('362aedc50178e464bed07296a7d2b191d3c69db4162ba02d91ef865970bb81df02ff99d89a81fa93128e9a19fd542972c15fd6a824048f0177e506c9229585a1')

package() {
    cd "$srcdir/tvmv-$pkgver/"
    install -Dm755 tvmv "$pkgdir"/usr/local/bin/tvmv
}
