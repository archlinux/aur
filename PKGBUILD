# Maintainer: 0-don <https://github.com/0-don>
pkgname=werkright-bin
pkgver=0.1.25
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
sha256sums_x86_64=('a58b6d098aed995a52e77e5fd3cfb0899219dfd1ee6d6b3a7497b3f2f77df52a')
sha256sums_aarch64=('15e2e4c630924817e41feccf1053ad15fd3fa02788580cc59f3a11bef58265bb')

package() {
  install -Dm755 werkright "$pkgdir/usr/bin/werkright"
  echo aur | install -Dm644 /dev/stdin "$pkgdir/usr/share/werkright/channel"
  install -Dm644 README.md "$pkgdir/usr/share/doc/werkright/README.md"
}
