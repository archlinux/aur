# Maintainer: 0-don <https://github.com/0-don>
pkgname=werkright-bin
pkgver=0.1.19
pkgrel=1
pkgdesc="Connects your own AI assistant to werkright, a CLI and MCP server for job search and applications"
arch=('x86_64' 'aarch64')
url="https://github.com/werkright/werkright-agent"
license=('AGPL-3.0-only')
depends=('glibc' 'gcc-libs')
optdepends=('chromium: runs the application forms, Chrome, Edge and Brave work too')
provides=('werkright')
conflicts=('werkright')
options=('!debug')
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/werkright-linux-x64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/werkright-linux-arm64.tar.gz")
sha256sums_x86_64=('43669c734a5361cbb05afa42cb6fd2409b934168e68b2acb1f5019eb5c8f384e')
sha256sums_aarch64=('25fef3fa4bf5bb653fde1b2d1e32189cd50b45b595a84e897eedeedf589b1cbf')

package() {
  install -Dm755 werkright "$pkgdir/usr/bin/werkright"
  install -Dm644 README.md "$pkgdir/usr/share/doc/werkright/README.md"
}
