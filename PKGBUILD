# Maintainer: tee < teeaur at duck dot com >
pkgname=librepdf-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="LibrePDF Studio — Private Desktop PDF Suite"
arch=(x86_64)
depends=(python-pymupdf)
url="https://github.com/PDFCraftTool/LibrePDF"
license=('Apache-2.0')
source_x86_64=("$url/releases/download/v$pkgver/LibrePDF.Studio-$pkgver-linux-amd64.deb")

package() {
  cd "$pkgdir"
  tar -xf "$srcdir"/data.tar.xz
}
b2sums_x86_64=('883de9b1712d047640d4bd3c98bce9a69180ceb14a234a684f7b47e119a01db2472fdaed33f12f1f08d761ff7dc7cad564e5074fbf61093bd1006bf3293d1c94')
