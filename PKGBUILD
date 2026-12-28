# Maintainer: 0-don <https://github.com/0-don>
pkgname=werkright-bin
pkgver=0.1.24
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
sha256sums_x86_64=('08ab1a618b9599e1166f5ba332d8cc6589353d51052a4e6c53e2eb6bcb5f6084')
sha256sums_aarch64=('c915f7f7bd21f377175209544e5f667f560f577d917c194c2a18063c16e0f9c3')

package() {
  install -Dm755 werkright "$pkgdir/usr/bin/werkright"
  echo aur | install -Dm644 /dev/stdin "$pkgdir/usr/share/werkright/channel"
  install -Dm644 README.md "$pkgdir/usr/share/doc/werkright/README.md"
}
