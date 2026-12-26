# Maintainer: 0-don <https://github.com/0-don>
pkgname=werkright-bin
pkgver=0.1.18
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
sha256sums_x86_64=('b9774845f270d9f80444599c7ce4f5cc83a2a8301e8a5d01faae62ed372d2fd8')
sha256sums_aarch64=('4b9fd2c7e697e073d2c4a4f55f146df2df0b634f379687125fd58ae7b8c6cf29')

package() {
  install -Dm755 werkright "$pkgdir/usr/bin/werkright"
  install -Dm644 README.md "$pkgdir/usr/share/doc/werkright/README.md"
}
