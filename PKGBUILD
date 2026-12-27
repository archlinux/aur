# Maintainer: 0-don <https://github.com/0-don>
pkgname=werkright-bin
pkgver=0.1.20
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
sha256sums_x86_64=('50427d8116694c33214eee7263be3015e0f39c2f48ff7e3fc9c4928ddc10e3b9')
sha256sums_aarch64=('f366d36367ad150a6372cf7b9390f183009c7471e401ca3d90558263846f68c3')

package() {
  install -Dm755 werkright "$pkgdir/usr/bin/werkright"
  install -Dm644 README.md "$pkgdir/usr/share/doc/werkright/README.md"
}
