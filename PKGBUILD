# Maintainer: 林之之 <qimuzi@aliyun.com>

pkgname=phitex-bin
pkgver=1.0.5
pkgrel=1
pkgdesc="Incremental TeX engine in Rust, byte-identical to pdfTeX (prebuilt binary)"
arch=('x86_64')
url="https://phitex.org"
license=('AGPL-3.0-only')
provides=('phitex')
conflicts=('phitex')
depends=('gcc-libs')
options=('!strip' '!debug')

source=("$pkgname-$pkgver.tar.gz::https://github.com/accl-kaust/PhiTeX/releases/download/v$pkgver/phitex-x86_64-linux.tar.gz")
sha256sums=('899c3cc9bb35a545dde7365f602e376593338207c3ac36c27263a7ad143d4d94')

package() {
    cd "$srcdir"
    install -Dm755 "phitex" "$pkgdir/usr/bin/phitex"
}
