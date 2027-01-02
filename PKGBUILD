# Copyright the Shelf contributors
# SPDX-License-Identifier: MIT

# Maintainer: tn3w
pkgname=shelf-books-bin
pkgver=0.1.0
pkgrel=2
pkgdesc='Read and manage your books: ebooks, PDFs and comics, with catalogue and sync'
arch=(x86_64 aarch64)
url='https://github.com/shelf-books/desktop'
license=(MIT)
depends=(gcc-libs glibc libglvnd libxkbcommon-x11 vulkan-icd-loader wayland)
provides=(shelf-books)
conflicts=(shelf-books)
options=(!strip !debug)
source_x86_64=("$url/releases/download/v$pkgver/shelf-books-$pkgver-linux-x64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/shelf-books-$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=(e419fcd1275ca2ae196085341065a90e2d8da6603101e97a540f39a3f30b6896)
sha256sums_aarch64=(eb1c6771cc515a3d18547f67dee77567f430c2ca901b31b0c7b06130ebcb4040)

package() {
    cd "shelf-books-$pkgver-linux-"*/
    install -d "$pkgdir/usr"
    cp -r --no-preserve=ownership bin share "$pkgdir/usr"
}
