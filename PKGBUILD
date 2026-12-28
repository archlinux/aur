# Maintainer: 0-don <https://github.com/0-don>
pkgname=werkright-bin
pkgver=0.1.22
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
sha256sums_x86_64=('75f0e2647d1a369b1bb70ec761bfbab9bf110498a6cdc18dde551ab1a6eecb22')
sha256sums_aarch64=('6d393657f52a868d4778a6372c059d4494005501a6588e9a800234c928e4e35a')

package() {
  install -Dm755 werkright "$pkgdir/usr/bin/werkright"
  install -Dm644 README.md "$pkgdir/usr/share/doc/werkright/README.md"
}
