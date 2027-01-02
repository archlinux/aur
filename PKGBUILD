# Maintainer: 0-don <https://github.com/0-don>
pkgname=werkright-bin
pkgver=0.1.26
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
sha256sums_x86_64=('93217893f4af4cf9c7d1e7f2188a776ad6cadf2cf6b948aa5615e6f74da3d4a3')
sha256sums_aarch64=('6105520ff578a317da84ec63ef59b630b1b7f5ebee767ab3e9ba25fe58107387')

package() {
  install -Dm755 werkright "$pkgdir/usr/bin/werkright"
  echo aur | install -Dm644 /dev/stdin "$pkgdir/usr/share/werkright/channel"
  install -Dm644 README.md "$pkgdir/usr/share/doc/werkright/README.md"
}
